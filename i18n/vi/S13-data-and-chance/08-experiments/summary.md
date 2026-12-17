---
title: Tóm tắt
source: content/S13-data-and-chance/08-experiments/summary.md
source_hash: "b37fa6e1"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, Mai không thể đếm các kết quả đồng khả năng cho một chiếc đinh ghim. Bạn ấy thả nó 100 lần và được mũi chĩa lên 62 lần, nên ước lượng của bạn ấy cho xác suất là 0.62.
- Mỗi lần lặp lại một phép thử là một phép thử, hay một lần thử. Nếu A xảy ra $f$ lần trong $n$ lần thử, tần số tương đối của A là $\tfrac{f}{n}$.
- Các tần số tương đối nằm từ 0 đến 1, tần số tương đối của “không A” bằng 1 trừ tần số tương đối của A, và các tần số tương đối của tất cả các kết quả cộng lại bằng 1 (@prop:frq-rf).
- Một xác suất đến từ các kết quả, trước phép thử. Một tần số tương đối đến từ dữ liệu, sau các lần thử, và nó thay đổi từ loạt thử này sang loạt thử khác.
- Đồ thị tần số tương đối cho thấy tần số tương đối sau mỗi lần thử. Lần thử thứ $n + 1$ làm nó thay đổi nhiều nhất là $\tfrac{1}{n + 1}$ (@prop:frq-jump), nên đồ thị yên dần.
- Khi số lần thử tăng lên, tần số tương đối có xu hướng tiến gần đến xác suất: đó là luật số lớn. Nó thường không chạm đúng xác suất.
- Một đồng xu không bù lại cho một loạt mặt sấp. Các lần tung mới pha loãng các lần tung cũ.
- Một xác suất thực nghiệm là tần số tương đối của nhiều lần thử, được dùng làm một ước lượng. Gộp các lần thử của nhiều nhóm cho một kết quả nằm giữa kết quả của các nhóm (@prop:frq-pool) và một ước lượng tốt hơn.
- Với xác suất $p$, một biến cố xảy ra khoảng $p \times n$ lần trong $n$ lần thử.
- Một mô phỏng thay một phép thử bằng con xúc xắc hoặc các chữ số ngẫu nhiên có cùng các xác suất. Hãy chọn $k$ trong mười chữ số cho xác suất $\tfrac{k}{10}$ (@prop:frq-digits).

## Ký hiệu

- $\tfrac{f}{n}$: tần số tương đối của một biến cố xảy ra $f$ lần trong $n$ lần thử.
