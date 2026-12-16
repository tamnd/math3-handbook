---
title: Tóm tắt
source: content/G1-topology/07-urysohn-tietze/summary.md
source_hash: "5664805c"
translator: agent
reviewed_by: ""
---

- Trong một không gian mêtric, các tập $\{ g < r \}$ của hàm $d(x, A)/(d(x, A) + d(x, B))$ là các tập mở lồng nhau. Mọi họ tập mở với $\overline{U_r} \subseteq U_s$ khi $r < s$, đánh chỉ số bởi một tập trù mật của $[0, 1]$, đều xác định một hàm liên tục (@lem:ury-family).
- Bổ đề Urysohn: hai tập đóng rời nhau của một không gian chuẩn tắc có một hàm liên tục $X \to [0, 1]$ bằng $0$ trên tập này và bằng $1$ trên tập kia (@thm:ury-urysohn). Chứng minh dùng tính chuẩn tắc để chọn các tập mở cho các số hữu tỉ nhị phân. Một không gian $T_1$ có các hàm như vậy là chuẩn tắc (@prop:ury-converse).
- Trên một lưới điểm ảnh, cách dựng nhị phân chạy được như một chương trình, đến một độ sâu do khe giữa các tập quyết định (@alg:ury-dyadic).
- Định lý Tietze: một hàm liên tục từ một tập đóng của một không gian chuẩn tắc vào $[-1, 1]$ mở rộng được ra toàn không gian, với cùng các chặn (@thm:ury-tietze). Chứng minh cộng các hàm Urysohn với các chặn co lại theo hệ số $\tfrac23$. Các hàm vào $\mathbb{R}$ và vào $(-1, 1)$ cũng mở rộng được (@thm:ury-tietze-unbounded).
- Giá của một hàm là bao đóng của tập nơi hàm khác $0$ (@def:ury-support). Một phủ mở hữu hạn của một không gian chuẩn tắc có thể co lại (@lem:ury-shrinking), và nó có một phân hoạch đơn vị phụ thuộc nó (@def:ury-partition-of-unity, @thm:ury-partition).
- Một đa tạp tôpô là một không gian Hausdorff đếm được thứ hai với các bản đồ lên các tập mở của $\mathbb{R}^n$ (@def:ury-manifold). Một đa tạp compact nhúng được vào một $\mathbb{R}^N$ nào đó (@thm:ury-manifold-embedding).
- Một không gian chính quy hoàn toàn tách các điểm khỏi các tập đóng bằng hàm (@def:ury-completely-regular). Chuẩn tắc suy ra chính quy hoàn toàn, chính quy hoàn toàn suy ra chính quy, và tính chính quy hoàn toàn truyền sang không gian con và tích (@prop:ury-hierarchy). Các không gian chính quy hoàn toàn là các không gian con của các khối lập phương $[0, 1]^J$ (@thm:ury-cube-embedding).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{supp} f$ | giá của một hàm $f$ | @sec:ury-partitions |
