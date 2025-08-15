import os
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.model_selection import train_test_split

# --------------------
# Read all CSV logs
# --------------------
LOGS_FOLDER = "logs"
csv_files = [os.path.join(LOGS_FOLDER, f) for f in os.listdir(LOGS_FOLDER) if f.endswith(".csv")]

data_frames = [pd.read_csv(f) for f in csv_files]
data = pd.concat(data_frames, ignore_index=True)
print(f"Loaded {len(csv_files)} log files with {len(data)} samples.")

# --------------------
# Prepare features
# --------------------
data['error'] = data['target_rpm'] - data['current_rpm']
X = data[['current_rpm', 'target_rpm', 'error']].values
y = data['throttle'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

X_train = torch.tensor(X_train, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
X_test = torch.tensor(X_test, dtype=torch.float32)
y_test = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

train_dataset = TensorDataset(X_train, y_train)
train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

# --------------------
# Define MLP model
# --------------------
class ThrottleMLP(nn.Module):
    def __init__(self, input_size=3):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_size, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1)
        )

    def forward(self, x):
        return self.net(x)

model = ThrottleMLP(input_size=3)
criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# --------------------
# Train MLP
# --------------------
epochs = 100
for epoch in range(epochs):
    model.train()
    running_loss = 0
    for xb, yb in train_loader:
        optimizer.zero_grad()
        preds = model(xb)
        loss = criterion(preds, yb)
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
    if (epoch+1) % 10 == 0:
        print(f"Epoch {epoch+1}/{epochs}, Loss: {running_loss/len(train_loader):.4f}")

# --------------------
# Evaluate & save
# --------------------
model.eval()
with torch.no_grad():
    mse = criterion(model(X_test), y_test)
    print(f"Test MSE: {mse.item():.4f}")

torch.save(model.state_dict(), "ml_mlp_model_pid.pth")
print("Trained MLP saved as ml_mlp_model_pid.pth")
