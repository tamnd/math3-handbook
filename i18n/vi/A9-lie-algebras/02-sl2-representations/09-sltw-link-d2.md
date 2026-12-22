---
title: "Liên kết: các dãy đơn đỉnh"
source: content/A9-lie-algebras/02-sl2-representations/09-sltw-link-d2.md
source_hash: "731c2a7f"
translator: agent
reviewed_by: ""
---

Nếu một dãy số đến từ phép đếm là danh sách các bội của các trọng cùng tính chẵn lẻ trong một môđun, thì nó phải tăng rồi giảm. Mục này áp dụng ý tưởng đó cho các phân hoạch trong một hộp.

## Các phân hoạch trong một hộp {#sec:sltw-link-d2-box link=D2}

Theo D2, @thm:qan-partitions-in-box, hệ số của $q^s$ trong [[gaussian-binomial|hệ số nhị thức Gauss]] $\binom{a + b}{a}_q$ là số $p(s)$ các phân hoạch của $s$ nằm vừa hộp $a \times b$: không quá $a$ phần, mỗi phần không quá $b$. Với hộp $3 \times 3$,
$$ \binom{6}{3}_q = 1 + q + 2q^2 + 3q^3 + 3q^4 + 3q^5 + 3q^6 + 2q^7 + q^8 + q^9 , $$ {#eq:sltw-box-three}
với tổng $20 = \binom{6}{3}$ tại $q = 1$ (@fig:sltw-gaussian).

::: figure fig:sltw-gaussian {fig=a9-sltw-gaussian width=0.95}
$20$ phân hoạch trong hộp $3 \times 3$, xếp thành các cột theo kích thước. Các cột có $1, 1, 2, 3, 3, 3, 3, 2, 1, 1$ phân hoạch. Một phân hoạch của $s$ có trọng $9 - 2s$ trong môđun $S^3V(3)$.
:::

Tính đối xứng $p(s) = p(ab - s)$ là @prop:qan-symmetry. Nó đến từ phần bù của một phân hoạch trong hộp. Việc $p$ tăng cho đến giữa thì khó hơn. Đó là định lý Sylvester, @thm:qan-unimodal, mà D2 phát biểu không chứng minh.

## Một tác động lên các phân hoạch {#sec:sltw-link-d2-action link=D2}

Stanley [@stanley1980] và Proctor [@proctor1982] chứng minh định lý bằng một tác động của $\mathfrak{sl}_2$. Bước chính là dựng một môđun có cơ sở là các phân hoạch trong hộp, với kích thước là trọng.

Lấy môđun $S^aV(b)$, với tác động @eq:sltw-symmetric-action. Gọi $v_0, \dots, v_b$ là cơ sở chuẩn của $V(b)$. Theo @thm:wedge-symmetric-basis các tích $v_{i_1}v_{i_2} \cdots v_{i_a}$ với $b \ge i_1 \ge i_2 \ge \dots \ge i_a \ge 0$ tạo thành một cơ sở của $S^aV(b)$. Một danh sách chỉ số như vậy là một phân hoạch có không quá $a$ phần, mỗi phần không quá $b$, trong đó ta bỏ các chỉ số $0$. Vậy viết $v_\pi$ cho tích ứng với phân hoạch $\pi$ trong hộp. Vì $v_i$ có trọng $b - 2i$,
$$ hv_\pi = \sum_{j=1}^{a} (b - 2i_j)\, v_\pi = (ab - 2\lvert \pi \rvert)\, v_\pi . $$ {#eq:sltw-box-weight}

Vậy $h$ là đường chéo trên cơ sở này, và bội của trọng $ab - 2s$ là $p(s)$. Bây giờ @prop:sltw-symmetric kết thúc chứng minh. Nó nói rằng $n_{\lambda + 2} \le n_\lambda$ với $\lambda \ge 0$. Với $\lambda = ab - 2s$ đó là
$$ p(s - 1) \le p(s) \qquad \text{với } 1 \le s \le ab/2 , $$
và $n_{-\lambda} = n_\lambda$ là $p(ab - s) = p(s)$. Vậy $p$ tăng cho đến giữa rồi giảm. Điều này chứng minh @thm:qan-unimodal, với $n = a + b$ và $k = a$.

Theo @eq:sltw-symmetric-action và @eq:sltw-action toán tử $f$ tác động lên một phân hoạch bằng cách thêm một ô theo mọi cách có thể:
$$ fv_\pi = \sum_{\pi'} (\text{một số nguyên dương}) \cdot v_{\pi'} , $$
lấy trên các phân hoạch $\pi'$ trong hộp có được từ $\pi$ khi thêm một ô. Chẳng hạn, trong hộp $3 \times 3$, $f$ đưa $v_2v_0v_0$ đến $3v_3v_0v_0 + 2v_2v_1v_0$, và $v_1v_1v_0$ đến $4v_2v_1v_0 + v_1v_1v_1$. @exr:sltw-partitions-in-a-box tính các hệ số và rút ra một kết luận mạnh hơn.

::: example ex:sltw-cubic-power (Môđun cho hộp 3 nhân 3)
Với $a = b = 3$ các trọng $9, 7, 5, 3, 1$ có các bội $1, 1, 2, 3, 3$. Theo @eq:sltw-multiplicity, $a_9 = 1$, $a_7 = 0$, $a_5 = 1$, $a_3 = 1$ và $a_1 = 0$. Vậy
$$ S^3V(3) \cong V(9) \oplus V(5) \oplus V(3), \qquad 20 = 10 + 6 + 4 . $$
Theo cách viết của @eq:sltw-box-three ba hạng tử là ba dây $1 + q + \dots + q^9$, $q^2 + \dots + q^7$ và $q^3 + \dots + q^6$.
:::

## Hơn cả đơn đỉnh {#sec:sltw-link-d2-sperner link=D2}

Phép phản xạ một biểu đồ qua đường chéo của nó đưa hộp $a \times b$ đến hộp $b \times a$. Vậy $S^aV(b)$ và $S^bV(a)$ có cùng các bội, và theo @prop:sltw-complete-reducibility chúng đẳng cấu. Đẳng cấu này được gọi là luật thuận nghịch Hermite. Với $a = 2$ và $b = 3$ nó nói rằng $S^2V(3) \cong S^3V(2) \cong V(6) \oplus V(2)$, có số chiều $10$.

Stanley dùng tác động này cho một phát biểu mạnh hơn. Sắp thứ tự các phân hoạch trong hộp theo quan hệ bao hàm của các biểu đồ. Một tập các phân hoạch trong đó không phân hoạch nào chứa một phân hoạch khác được gọi là một phản xích. Mọi phân hoạch có cùng kích thước $s$ tạo thành một phản xích, có $p(s)$ phần tử.

Định lý Stanley nói rằng không phản xích nào trong hộp $a \times b$ có nhiều hơn $p(\lfloor ab/2 \rfloor)$ phần tử [@stanley1980].

@exr:sltw-partitions-in-a-box chứng minh nó bằng toán tử $f$.

::: check chk:sltw-link-d2
1. Liệt kê các phân hoạch trong hộp $2 \times 2$ theo kích thước và phân tích $S^2V(2)$.
2. Phân hoạch rỗng có trọng nào trong $S^aV(b)$, và vectơ nguyên thủy là gì?
3. $S^2V(b)$ có những hạng tử nào với $b = 4$?
:::
