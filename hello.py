import torch

print("I am editing code on a phone and it actually works")
print("Stelhen Edwards")
print("Marketa Edwards")
print("torch version:", torch.__version__)

a = torch.randn(2, 3)
b = torch.randn(3, 4)

c = a @ b

print("a shape:", a.shape)
print("b shape:", b.shape)
print("c shape:", c.shape)
print(c)
