import torch
# 加载.pth文件
model = torch.load('mnist_model.pth')
print(model)  # 打印模型内容