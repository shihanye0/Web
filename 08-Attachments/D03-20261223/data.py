import torch
from torch.utils.data import Dataset, DataLoader
import polars as pl
from start_here import read_frames

class RobotDataset(Dataset):

    def __init__(self, data):
        self.data = data

    def __len__(self):
        return self.data.height

    def __getitem__(self, idx):
        # 根据索引取出一行数据
        row = self.data.row(idx, named=True)

        # 取出当前状态
        state = torch.tensor(row["observation.state"],dtype=torch.float32)
        # 取出动作标签
        action = torch.tensor(row["action"],dtype=torch.float32)

        # 保留样本来源
        episode_id = row["episode_index"]
        frame_id = row["frame_index"]

        return {
            "state": state,
            "action": action,
            "episode_id": episode_id,
            "frame_id": frame_id,
        }

if __name__ == "__main__":

    # 读取原始数据
    data = read_frames()

    # 筛选训练集，按照轨迹和帧号排序
    train_data = data.filter(
        pl.col("episode_index") < 40
    ).sort(["episode_index", "frame_index"])

    # 创建数据集
    dataset = RobotDataset(train_data)

    # 创建 DataLoader
    loader = DataLoader(
        dataset,
        batch_size = 7,
        shuffle = False,
        drop_last = False,
    )

    # 取出第一批
    batch = next(iter(loader))

    print("样本总数：", len(dataset))
    print("批次总数：", len(loader))
    

    print("状态形状：", batch["state"].shape)
    print("动作形状：", batch["action"].shape)

    print("轨迹编号：", batch["episode_id"])
    print("帧编号：", batch["frame_id"])

    # 获取第43号 Batch
    for i, batch in enumerate(loader):
        if i == 43:
            break
    else:
        raise IndexError("当前数据不足 44 批，无法回查编号 43 的批次")

    print("第 43 号批次的轨迹编号：", batch["episode_id"])
    print("第 43 号批次的帧编号：", batch["frame_id"])

    # 同一个下标取出第 4 个样本的来源、状态和动作。
    idx = 3
    episode_id = batch["episode_id"][idx].item()
    frame_id = batch["frame_id"][idx].item()
    state = batch["state"][idx]
    action = batch["action"][idx]
    print(f"回查轨迹 {episode_id}，帧号 {frame_id}")
    print("状态：", state)
    print("动作：", action)

    # 不同轨迹可以有相同帧号，所以两个条件要同时满足。
    original = data.filter(
        (pl.col("episode_index") == episode_id)
        & (pl.col("frame_index") == frame_id)
    )
    if original.height != 1:
        raise ValueError(f"预期唯一原帧，实际找到 {original.height} 行")
    row = original.row(0, named=True)

    # 这里只做了组批，没有归一化，六个分量应与原帧逐一相等。
    if not torch.equal(state, torch.tensor(row["observation.state"], dtype=torch.float32)):
        raise ValueError("状态与原帧不一致")
    if not torch.equal(action, torch.tensor(row["action"], dtype=torch.float32)):
        raise ValueError("动作与原帧不一致")
    print("核对通过：状态和动作均与原帧一致")
