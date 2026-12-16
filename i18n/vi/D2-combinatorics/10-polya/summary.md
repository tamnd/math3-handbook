---
title: Tóm tắt
source: content/D2-combinatorics/10-polya/summary.md
source_hash: "3293c297"
translator: agent
reviewed_by: ""
---

- Một nhóm hoán vị trên một tập hữu hạn $X$ là một tập các hoán vị của $X$ đóng với phép hợp thành và phép lấy nghịch đảo. Nhóm cyclic $C_n$, nhóm nhị diện $D_n$, nhóm đối xứng $S_n$ và 24 phép quay của một hình lập phương là các ví dụ chính.
- Một nhóm $G$ tác động lên các cách tô màu của $X$ bởi $g \cdot f = f \circ g^{-1}$. Các quỹ đạo là các lớp cách tô màu sai khác $G$. Theo định lý quỹ đạo-nhóm con ổn định, $\lvert G \cdot y \rvert \cdot \lvert G_y \rvert = \lvert G \rvert$.
- Bổ đề Burnside: số các quỹ đạo bằng trung bình số các điểm bất động, $\frac{1}{\lvert G \rvert} \sum_g \operatorname{fix}(g)$. Một cách tô màu được $g$ giữ cố định khi và chỉ khi nó là hằng trên các chu trình của $g$, nên $g$ giữ cố định $k^{c(g)}$ cách tô bằng $k$ màu.
- Có $\frac{1}{n} \sum_{d \mid n} \varphi(d) \, k^{n/d}$ vòng cổ gồm $n$ hạt với $k$ màu. Trường hợp $n$ nguyên tố cho định lý Fermat nhỏ. Các vòng tay, tức các vòng cổ sai khác cả phép phản xạ, được đếm bằng các chu trình của các phép phản xạ.
- Chỉ số chu trình $Z(G)$ là trung bình của $p_1^{m_1(g)} \cdots p_n^{m_n(g)}$ trên $g \in G$, trong đó $m_j(g)$ là số chu trình độ dài $j$. Với $S_n$ nó bằng $\sum_m p^m / z_m$, với $z_m = \prod_j j^{m_j} m_j!$.
- Định lý Pólya: bảng kê mẫu, đếm các lớp cách tô màu theo số điểm của mỗi màu, bằng $Z(G)$ với $p_j = y_1^j + \dots + y_k^j$.
- Các đồ thị trên $n$ đỉnh sai khác đẳng cấu là các cách tô các cặp bằng hai màu sai khác nhóm cặp của $S_n$. Kiểu chu trình của một hoán vị trên các cặp suy ra từ kiểu chu trình của nó trên các đỉnh, và số đếm là $\sum_m 2^{c(m)}/z_m$: $1, 2, 4, 11, 34, 156, \dots$.
- $\sum_n Z(S_n) t^n = \exp \bigl( \sum_k p_k t^k / k \bigr)$. Với $p_k = B(x^k)$, $Z(S_j)$ đếm các đa tập gồm $j$ đối tượng của một lớp, và tổng theo $j$ là phép dựng đa tập của Chương 7. Các đa tập gồm đúng 3 và 4 gốc đếm các ancol và các ankan.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{fix}(g)$ | số các điểm được $g$ giữ cố định | @sec:pol-burnside |
| $Z(G)$ | chỉ số chu trình của một nhóm hoán vị $G$ | @sec:pol-cycle-index |
| $p_k$ | biến của chỉ số chu trình ứng với các chu trình độ dài $k$; trong định lý Pólya, tổng lũy thừa $y_1^k + \dots + y_m^k$ | @sec:pol-cycle-index |
