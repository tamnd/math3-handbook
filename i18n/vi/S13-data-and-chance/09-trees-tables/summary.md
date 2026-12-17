---
title: Tóm tắt
source: content/S13-data-and-chance/09-trees-tables/summary.md
source_hash: "1a72f33b"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, Leo đã cộng $\tfrac{1}{2}$ và $\tfrac{1}{3}$ cho mặt ngửa rồi màu đỏ. Bảng của đồng xu và vòng quay có 6 kết quả đồng khả năng, và chỉ một kết quả thắng, nên xác suất là $\tfrac{1}{6} = \tfrac{1}{2} \times \tfrac{1}{3}$.
- Các kết quả của một phép thử hai giai đoạn là các cặp. Một bảng kết quả có giai đoạn thứ nhất ở cột bên trái, giai đoạn thứ hai ở hàng trên cùng, và một cặp trong mỗi ô.
- Các cặp $(a, b)$ và $(b, a)$ là hai kết quả khác nhau.
- Với hai con xúc xắc, các tổng $s$ và $14 - s$ có cùng xác suất (@prop:tre-mirror).
- Một sơ đồ cây có một nhánh cho mỗi kết quả của mỗi giai đoạn; mỗi đường đi là một kết quả. Sơ đồ cây dùng được cho ba giai đoạn, và khi giai đoạn thứ hai phụ thuộc vào giai đoạn thứ nhất.
- Khi lấy có hoàn lại, vật thứ nhất được trả lại trước lần lấy thứ hai. Khi lấy không hoàn lại, nó ở ngoài, và giai đoạn thứ hai có ít hơn một kết quả.
- Quy tắc nhân: $m$ kết quả, rồi $n$ kết quả sau mỗi kết quả đó, cho $m \times n$ kết quả (@thm:tre-product). Với ba giai đoạn, có $m \times n \times k$ kết quả (@prop:tre-three).
- Khi mọi cặp là đồng khả năng, $P(\text{A, rồi B}) = P(\text{A}) \times P(\text{B})$ (@prop:tre-multiply). Khi lấy không hoàn lại, quy tắc này không áp dụng được nguyên như vậy.
- Ba đồng xu cho 0, 1, 2 và 3 mặt ngửa với các xác suất $\tfrac{1}{8}$, $\tfrac{3}{8}$, $\tfrac{3}{8}$ và $\tfrac{1}{8}$.
- Để kiểm tra một xác suất bằng thực nghiệm, hãy dự đoán số lần, thực hiện nhiều lần thử, và so sánh các tần số tương đối với các xác suất.

## Ký hiệu

- $P(\text{A, rồi B})$: xác suất để A xảy ra ở giai đoạn thứ nhất và rồi B ở giai đoạn thứ hai.
- $\text{R}_1$, $\text{R}_2$: hai thẻ cùng màu, được đặt tên để phân biệt chúng.
