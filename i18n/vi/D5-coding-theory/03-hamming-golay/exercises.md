---
title: "Bài tập"
source: content/D5-coding-theory/03-hamming-golay/exercises.md
source_hash: "e975ba4e"
translator: agent
reviewed_by: ""
---

::: exercise exr:hgol-decode-seven {level=1}
Giải mã các từ $1011001$, $0101010$ và $1111110$ bằng mã $[7, 4]$ của @eq:hamming-matrix.
:::

::: exercise exr:hgol-ham-three-three {level=1}
Viết ra 13 cột của ma trận kiểm tra của $\operatorname{Ham}(3, 3)$ theo thứ tự của @alg:hgol-hamming. Kiểm tra bằng các con số rằng mã này hoàn hảo. Giải mã từ có chữ cái 2 tại vị trí 1, chữ cái 1 tại vị trí 13 và 0 ở mọi vị trí khác.
:::

::: exercise exr:hgol-simplex-distribution {level=1}
Tìm phân bố trọng số của mã đơn hình $[7, 3]$. Sau đó tìm phân bố trọng số của mã mở rộng của nó, và của các mã đục lỗ và rút ngắn của nó tại vị trí 1.
:::

::: exercise exr:hgol-football {level=1}
Một trò cá cược bóng đá yêu cầu đoán kết quả của $n$ trận đấu, mỗi trận là thắng, hòa hoặc thua. Một lần đặt cược là một từ trong $\{0, 1, 2\}^n$. Hãy chỉ ra cách chọn 9 lần đặt cược cho 4 trận đấu sao cho luôn có một lần đặt cược đoán đúng ít nhất 3 kết quả. Các mã tam phân hoàn hảo cho bao nhiêu lần đặt cược với 13 trận đấu và ít nhất 12 kết quả đúng, và với 11 trận đấu và ít nhất 9 kết quả đúng?
:::

::: exercise exr:hgol-hamming-order {level=2}
Chứng minh @thm:hgol-hamming-perfect theo một thứ tự khác. Trước hết, từ cách chọn các cột, hãy chứng minh rằng mọi từ của $\mathbb{F}_q^n$ nằm trong khoảng cách 1 của đúng một từ mã. Từ đó suy ra số từ mã và khoảng cách tối thiểu.
:::

::: exercise exr:hgol-modify-many {level=2}
Chứng minh @prop:hgol-modify cho nhiều vị trí. Cho $C$ là một mã $[n, k, d]_q$. Chứng minh rằng xóa $s < d$ vị trí cho một mã $[n - s, k]_q$ có khoảng cách tối thiểu ít nhất là $d - s$. Chứng minh rằng rút ngắn tại $s < k$ vị trí cho một mã có số chiều ít nhất là $k - s$ và khoảng cách tối thiểu ít nhất là $d$.
:::

::: exercise exr:hgol-simplex-induction {level=2}
Chứng minh @thm:hgol-simplex-weights bằng quy nạp theo $r$. Lấy làm các cột của ma trận có $r + 1$ hàng các vectơ $(h, 0)$, với $h$ là một cột của ma trận có $r$ hàng, và các vectơ $(v, 1)$ với $v \in \mathbb{F}_q^r$.
:::

::: exercise exr:hgol-extend-converse {level=2}
Chứng minh @prop:hgol-extend-odd. Với $d$ lẻ và $k \ge 1$, hãy suy ra rằng tồn tại một mã nhị phân $[n, k, d]$ khi và chỉ khi tồn tại một mã nhị phân $[n + 1, k, d + 1]$.
:::

::: exercise exr:hgol-shorten-dual {level=2}
Cho $C$ là một mã tuyến tính độ dài $n \ge 2$. Chứng minh rằng mã đối ngẫu của mã đục lỗ của $C$ tại $i$ là mã rút ngắn của $C^{\perp}$ tại $i$. Suy ra rằng mã đối ngẫu của mã rút ngắn của $C$ là mã đục lỗ của $C^{\perp}$. Kiểm tra điều này với mã đơn hình $[7, 3, 4]$.
:::

::: exercise exr:hgol-hats {level=2}
Mỗi người trong số $n = 2^r - 1$ người chơi nhận một chiếc mũ ghi 0 hoặc 1, theo các lần tung đồng xu cân đối và độc lập. Mỗi người nhìn thấy mọi chiếc mũ trừ mũ của chính mình. Cùng một lúc, mỗi người nói 0, nói 1 hoặc bỏ qua. Cả nhóm thắng nếu có ít nhất một người chơi đoán đúng mũ của chính mình và không người chơi nào đoán sai. Hãy dùng mã Hamming để thắng với xác suất $n/(n + 1)$. Chứng minh rằng không có chiến lược cố định nào làm tốt hơn.
:::

::: exercise exr:hgol-golay-from-eight {level=3}
Chứng minh @thm:hgol-golay24 theo một cách khác, cho một mã xây dựng từ độ dài 8. Gọi $A$ là mã nhị phân sinh bởi bảy dịch chuyển vòng của $1101000$, mỗi dịch chuyển được mở rộng bằng bit chẵn lẻ của nó. Gọi $A'$ là mã xây dựng tương tự với $1011000$. Cả hai đều là các mã $[8, 4, 4]$ tự đối ngẫu, và $A \cap A' = \{0, 11 \dots 1\}$. Chứng minh rằng các từ $(a + x, \ b + x, \ a + b + x)$ với $a, b \in A$ và $x \in A'$ tạo thành một mã $[24, 12, 8]$ tự đối ngẫu.
:::

::: exercise exr:hgol-golay-cover {level=3}
Từ @thm:hgol-golay23-perfect, hãy chứng minh rằng mọi từ có trọng số lẻ trong $\mathbb{F}_2^{24}$ có khoảng cách không quá 3 tới đúng một từ mã của $\mathcal{G}_{24}$. Chứng minh rằng một từ có trọng số chẵn hoặc có khoảng cách không quá 2 tới đúng một từ mã, hoặc có khoảng cách 4 tới đúng sáu từ mã.
:::

::: exercise exr:hgol-golay-size {level=3}
Cho $C$ là một mã nhị phân hoàn hảo độ dài 23 với bán kính 3, không giả thiết là tuyến tính. Chứng minh rằng nó có $2^{12}$ từ. Giả sử $0 \in C$. Chứng minh rằng $C$ có đúng 253 từ trọng số 7.
:::

::: exercise exr:hgol-golay-note {level=4 source=golay1949}
Golay tìm các mã hoàn hảo trong các hàng của tam giác Pascal.

1. Hãy viết chương trình tìm các số $n < 200$ và $n > 2t + 1$ sao cho $V_2(n, t)$ là một lũy thừa của 2, với $t = 2$ và $t = 3$.
2. Giả sử tồn tại một mã $[90, 78, 5]$, và gọi $\rho$ là số cột có trọng số lẻ trong một ma trận kiểm tra. Hãy đếm các hội chứng có trọng số lẻ và tìm một phương trình cho $\rho$. Chứng minh rằng mã này không tồn tại.
3. Vì sao cùng phép đếm đó không loại trừ được độ dài 23?
:::

::: exercise exr:hgol-golay-words {level=2 compute=true}
Liệt kê 4096 từ của $\mathcal{G}_{24}$ và của $\mathcal{G}_{23}$ bằng @alg:hgol-weights và in ra cả hai phân bố trọng số. Sau đó kiểm tra trực tiếp @eq:hgol-octads: với mỗi tập năm vị trí, đếm các từ trọng số 8 có chữ số 1 tại các vị trí đó.
:::

::: exercise exr:hgol-lean-ball {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy chứng minh bằng phép tính trực tiếp rằng $\sum_{i \le 3} \binom{23}{i} = 2^{11}$. Viết tổng trên `Finset.range 4` bằng `Nat.choose`. Sau đó chứng minh lại bằng cách tách các số hạng cuối ra với `Finset.sum_range_succ`.
:::
