# Đường đi ngắn nhất trên đồ thị

Bài tập lớn: cài đặt và so sánh các thuật toán Dijkstra, Bellman-Ford, Floyd-Warshall và Johnson. Chương trình đọc đồ thị từ file và xuất kết quả ra `.txt` hoặc `.csv`.

## Cài đặt

Tại thư mục gốc của dự án:

```bash
python -m venv .venv
source .venv/bin/activate        # bash, zsh
# source .venv/bin/activate.fish # fish
# .venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

`src/main.py` chỉ dùng thư viện chuẩn của Python (3.8 trở lên). NumPy và Matplotlib chỉ cần cho phần thực nghiệm và vẽ biểu đồ.

## Hướng dẫn sử dụng

### 1. Tạo file đồ thị

```text
# Ghi chú bắt đầu bằng dấu #
5 6
0 1 4
0 2 1
2 1 2
1 3 1
2 3 5
3 4 3
```

- Dòng đầu tiên: `n m` (số đỉnh, số cạnh).
- `m` dòng tiếp theo: `u v w` (cạnh từ `u` đến `v`, trọng số `w`).
- Đỉnh đánh số từ `0` đến `n - 1`.
- Trọng số là số nguyên hoặc số thực, được phép âm.
- Đồ thị **có hướng**. Với cạnh vô hướng, khai báo cả `u v w` và `v u w`, và tính là 2 cạnh trong `m`. Cạnh vô hướng trọng số âm sẽ tạo thành chu trình âm.

File mẫu: [`data/graph_mau.txt`](data/graph_mau.txt).

Có thể sinh file đồ thị ngẫu nhiên thay vì gõ tay (trọng số từ 1 đến 100, cùng tham số thì ra cùng đồ thị):

```bash
python src/graph_gen.py 100 500 data/graph_100.txt   # 100 đỉnh, 500 cạnh
```

### 2. Chạy chương trình

```bash
python src/main.py <file_do_thi> [--algo THUAT_TOAN] [--source DINH] [-o FILE_KET_QUA]
```

| Tùy chọn | Ý nghĩa | Mặc định |
|---|---|---|
| `--algo` | `dijkstra`, `bellman-ford`, `floyd`, `johnson` | `dijkstra` |
| `--source` | Đỉnh nguồn | `0` với `dijkstra`, `bellman-ford` |
| `-o`, `--output` | File kết quả. Đuôi `.csv` ghi dạng bảng, đuôi khác ghi dạng báo cáo | `ketqua.txt` |

File kết quả trùng tên sẽ bị ghi đè.

### 3. Chọn thuật toán

| Thuật toán | Bài toán | Trọng số âm | Kết quả xuất ra |
|---|---|---|---|
| `dijkstra` | Một đỉnh nguồn | Không | Khoảng cách và đường đi |
| `bellman-ford` | Một đỉnh nguồn | Có | Khoảng cách và đường đi |
| `floyd` | Mọi cặp đỉnh | Có | Ma trận khoảng cách. Thêm đường đi từ `--source` nếu xuất báo cáo |
| `johnson` | Mọi cặp đỉnh | Có | Ma trận khoảng cách |

`johnson` bỏ qua `--source`.

### 4. Ví dụ

Đường đi ngắn nhất từ đỉnh 0:

```bash
python src/main.py data/graph_mau.txt --algo dijkstra --source 0 -o ketqua.txt
```

```text
Dinh nguon: 0
0 -> 0: 0  (0)
0 -> 1: 3  (0 -> 2 -> 1)
0 -> 2: 1  (0 -> 2)
0 -> 3: 4  (0 -> 2 -> 1 -> 3)
0 -> 4: 7  (0 -> 2 -> 1 -> 3 -> 4)
```

Ma trận khoảng cách mọi cặp đỉnh:

```bash
python src/main.py data/graph_mau.txt --algo floyd -o matran.csv
```

```text
,0,1,2,3,4
0,0,3,1,4,7
1,INF,0,INF,1,4
2,INF,2,0,3,6
3,INF,INF,INF,0,3
4,INF,INF,INF,INF,0
```

`INF` nghĩa là không có đường đi.

### 5. Thông báo lỗi thường gặp

| Thông báo | Cách xử lý |
|---|---|
| `Dijkstra khong dung duoc voi trong so am` | Dùng `--algo bellman-ford` |
| `Do thi co chu trinh am` | Sửa đồ thị. `bellman-ford` chỉ phát hiện chu trình âm đi tới được từ đỉnh nguồn |
| `khai bao ... canh nhung doc duoc ...` | Sửa `m` cho khớp số dòng cạnh |
| `dong ...: ...` | Sửa dòng được chỉ ra trong file đồ thị |
| `dinh nguon phai nam trong khoang ...` | Chọn `--source` từ `0` đến `n - 1` |

## Thực nghiệm và biểu đồ

```bash
python src/experiment.py   # tìm mật độ ngưỡng, ghi results/threshold.csv
python src/plot.py         # vẽ biểu đồ từ results/sweep_n100_numpy.csv
```

- `experiment.py` ghi đè `results/threshold.csv`. Số đo thời gian thay đổi theo máy và giữa các lần chạy.
- Để đo lại `sweep_n100_numpy.csv`, bỏ chú thích 3 dòng gọi `sweep` ở cuối `src/experiment.py`.
- `plot.py` ghi `results/hinh2_thoi_gian_theo_mat_do.png`.

## Cấu trúc thư mục

| Đường dẫn | Nội dung |
|---|---|
| `src/main.py` | Chương trình dòng lệnh |
| `src/graph_io.py` | Đọc đồ thị, ghi kết quả |
| `src/dijkstra.py` | Dijkstra (mảng và heap) |
| `src/bellman_ford.py` | Bellman-Ford |
| `src/floyd_warshall.py` | Floyd-Warshall (Python) |
| `src/floyd_warshall_np.py` | Floyd-Warshall (NumPy) |
| `src/johnson.py` | Johnson |
| `src/all_pairs.py` | Chạy Dijkstra từ mọi đỉnh |
| `src/counterexample.py` | Phản ví dụ: Dijkstra với trọng số âm |
| `src/graph_gen.py` | Sinh đồ thị ngẫu nhiên |
| `src/experiment.py`, `src/plot.py` | Đo thời gian, vẽ biểu đồ |
| `data/` | Đồ thị mẫu |
| `results/` | Số liệu và biểu đồ |
