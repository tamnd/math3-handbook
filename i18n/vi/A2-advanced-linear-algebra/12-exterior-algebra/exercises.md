---
title: Bài tập
source: content/A2-advanced-linear-algebra/12-exterior-algebra/exercises.md
source_hash: "d41f7959"
translator: agent
reviewed_by: ""
---

::: exercise exr:wedge-compute {level=1}
Làm việc trong $\Lambda F^4$ với cơ sở $e_S$.

1. Viết $(e_1 + e_2) \wedge (e_3 - e_4)$ trong cơ sở của $\Lambda^2 F^4$.
2. Viết $(e_1 + 2e_3) \wedge (e_2 + e_3) \wedge (e_1 - e_4)$ trong cơ sở của $\Lambda^3 F^4$.
3. Tìm $(e_1 + e_2) \wedge (e_1 \wedge e_2 + e_3 \wedge e_4)$.
:::

::: exercise exr:wedge-alternating-check {level=1}
Ánh xạ nào trong các ánh xạ sau là đa tuyến tính, và ánh xạ đa tuyến tính nào trong số đó là thay phiên? Với một ánh xạ không thay phiên, hãy đưa ra các đối số cho thấy điều đó.

1. $(u, v) \mapsto u_1 v_2 - u_2 v_1$ trên $F^2 \times F^2$.
2. $(u, v) \mapsto u_1 v_2 + u_2 v_1$ trên $F^2 \times F^2$, với $F = \mathbb{R}$.
3. $(A, B) \mapsto AB - BA$ trên các cặp ma trận cỡ $n \times n$.
4. $(u, v, w) \mapsto u \times (v \times w)$ trên $(\mathbb{R}^3)^3$.
5. $(p, q) \mapsto p\, q' - p'\, q$ trên các cặp đa thức thực, trong đó $p'$ là đạo hàm.
:::

::: exercise exr:wedge-dims {level=1}
Cho $\dim V = 6$.

1. Tìm $\dim \Lambda^k V$ với $k = 0, \dots, 6$, và $\dim \Lambda V$. Với $k$ nào thì $\Lambda^k V$ lớn nhất?
2. Tìm $\dim S^2 V$ và $\dim S^3 V$.
3. Kiểm tra rằng $\dim V \otimes V = \dim S^2 V + \dim \Lambda^2 V$.
:::

::: exercise exr:wedge-independence-test {level=1}
Trong $\mathbb{R}^4$ cho $v_1 = (1, 0, 1, 0)$ và $v_2 = (0, 1, 0, 1)$.

1. Tính $\omega = v_1 \wedge v_2$.
2. Dùng @cor:wedge-span để xác định xem $(1, 1, 1, 1)$ và $(1, 1, 0, 0)$ có nằm trong bao tuyến tính của $v_1$ và $v_2$ không.
:::

::: exercise exr:wedge-cauchy-binet-compute {level=1}
Cho $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 2 & 1 \\ 0 & 1 \\ 1 & 3 \end{bmatrix}$. Tính $\det(AB)$ trực tiếp và bằng @eq:wedge-cauchy-binet. Công thức cho gì đối với $\det(BA)$?
:::

::: exercise exr:wedge-planes-meet {level=2}
Cho $U$ và $W$ là các không gian con của $V$ có số chiều $k$ và $l$, và cho $\omega_U$ và $\omega_W$ là tích ngoài của các cơ sở của $U$ và của $W$.

1. Chứng minh rằng $U \cap W = 0$ khi và chỉ khi $\omega_U \wedge \omega_W \ne 0$.
2. Trong $F^4$, xác định xem mặt phẳng $U$ sinh bởi $e_1 + e_2$ và $e_3 + e_4$ có cắt mặt phẳng sinh bởi $e_1 + e_3$ và $e_2 + e_4$ tại một vectơ khác không hay không, và làm tương tự với mặt phẳng sinh bởi $e_1$ và $e_3$.
3. Chứng minh rằng các mặt phẳng trong $F^4$ cắt $U$ tại một vectơ khác không có tọa độ Plücker thỏa một phương trình tuyến tính, và tìm phương trình đó.
:::

::: exercise exr:wedge-lagrange {level=2}
1. Chứng minh đẳng thức Lagrange @eq:wedge-lagrange với $u, v \in \mathbb{R}^n$ bằng cách khai triển hai vế.
2. Suy ra bất đẳng thức Cauchy-Schwarz $|\langle u, v \rangle| \le |u|\, |v|$, với dấu bằng khi và chỉ khi $u$ và $v$ phụ thuộc tuyến tính.
3. Với $n = 3$, suy ra $|u \times v|^2 = |u|^2 |v|^2 - \langle u, v \rangle^2$.
:::

::: exercise exr:wedge-hodge-r4 {level=2}
Cho $V = \mathbb{R}^4$ với tích trong và định hướng chuẩn tắc.

1. Tìm $\star e_S$ với sáu tập $S$ có hai phần tử.
2. Chứng minh rằng $\star \star = \mathrm{id}$ trên $\Lambda^2 \mathbb{R}^4$, và tìm các cơ sở của hai không gian riêng của $\star$, ứng với các trị riêng $1$ và $-1$.
3. Chứng minh rằng $\omega \wedge \omega = \langle \omega, \star \omega \rangle \, \mathrm{vol}$ với $\omega \in \Lambda^2 \mathbb{R}^4$. Suy ra rằng một $\omega$ khác không với $\star \omega = \omega$ là không khả phân.
:::

::: exercise exr:wedge-symmetric-construction {level=2}
Cho $B_k$ là không gian con của $V^{\otimes k}$ sinh bởi các hiệu của hai tensor thuần khác nhau bởi phép hoán đổi hai nhân tử.

1. Chứng minh rằng $V^{\otimes k} / B_k$, với $v_1 \cdots v_k$ là lớp của $v_1 \otimes \dots \otimes v_k$, là một lũy thừa đối xứng của $V$.
2. Với $V = F^2$ và $k = 2$, tìm một cơ sở của $B_2$ và kiểm tra rằng $\dim V^{\otimes 2} / B_2 = 3$.
:::

::: exercise exr:wedge-plucker-proof {level=2}
Hoàn tất chứng minh của @thm:wedge-decomposable. Mở rộng các hệ số bởi $p_{ji} = -p_{ij}$ và $p_{ii} = 0$, và đặt $R(a, b, c, d) = p_{ab}\, p_{cd} - p_{ac}\, p_{bd} + p_{ad}\, p_{bc}$.

1. Với $\omega = u \wedge v$, chứng minh rằng mười hai số hạng của $R(a, b, c, d)$ triệt tiêu nhau từng cặp.
2. Chứng minh rằng $R$ đổi theo dấu của hoán vị khi bốn chỉ số của nó được hoán vị.
3. Giả sử mọi hệ thức đều đúng, $p_{ab} = 1$, và cho $u$ và $v$ như trong chứng minh. Chứng minh rằng $u \wedge v = \omega$.
4. Chứng minh rằng hệ số của $e_a \wedge e_b \wedge e_c \wedge e_d$ trong $\omega \wedge \omega$ là $2 R(a, b, c, d)$ với $a < b < c < d$.
:::

::: exercise exr:wedge-inner-proof {level=2}
Viết ra chứng minh của @prop:wedge-inner. Chứng minh rằng dạng $B$ đối xứng, rằng $B(e_S, e_T)$ bằng 1 khi $S = T$ và bằng 0 trong các trường hợp còn lại, và kết luận rằng $B$ xác định dương.
:::

::: exercise exr:wedge-hodge-unique {level=2}
Cho $\gamma \in \Lambda^{n-k} V$ với $\alpha \wedge \gamma = 0$ với mọi $\alpha \in \Lambda^k V$. Chứng minh rằng $\gamma = 0$, và suy ra phần duy nhất của @prop:wedge-hodge-exists.
:::

::: exercise exr:wedge-lean-finrank {level=2 lean=true}
Trong Mathlib lũy thừa ngoài là `⋀[R]^n M`, và `exteriorPower.finrank_eq` nói rằng `finrank` của nó là `(finrank R M).choose n`.

1. Phát biểu và chứng minh trong Lean rằng `Module.finrank ℚ (⋀[ℚ]^2 (Fin 4 → ℚ)) = 6`.
2. Điều này kiểm tra phần nào của @thm:wedge-basis?
:::

::: lean exr:wedge-lean-finrank
:::

::: exercise exr:wedge-lean-dependent {level=2 lean=true}
Trong Mathlib một ánh xạ thay phiên của các vectơ $v : \iota \to M$ là một hạng tử của `M [⋀^ι]→ₗ[R] N`. Tìm bổ đề `AlternatingMap.map_linearDependent` và dùng nó để chứng minh: nếu `f : M [⋀^Fin 3]→ₗ[ℚ] N` và `¬ LinearIndependent ℚ v`, thì `f v = 0`. Đây là phần nào của @prop:wedge-alternating-rules?
:::

::: lean exr:wedge-lean-dependent
:::

::: exercise exr:wedge-go-volume {level=2 compute=true}
Dùng gói `examples/A2/exterior`.

1. Viết một phép thử lấy ngẫu nhiên ba vectơ của $\mathbb{R}^5$ và so sánh `Norm(WedgeVectors(u, v, w))` với `GramVolume(u, v, w)`. Hiệu số lớn cỡ nào với các phần tử cỡ 1, và với các phần tử cỡ $10^6$?
2. Lấy ngẫu nhiên hai vectơ của $\mathbb{R}^4$ và tính `PluckerRelation` trên các tọa độ Plücker của chúng. Kết quả phải bằng 0; nó cách 0 bao xa?
:::

::: exercise exr:wedge-n-minus-one {level=3}
Cho $\dim V = n$. Chứng minh rằng mọi phần tử của $\Lambda^{n-1} V$ đều khả phân. (Với $n = 3$ điều này nói rằng mọi 2-vectơ trong không gian là tích ngoài của hai vectơ, nên nó là một hình bình hành.) Gợi ý: với $\omega \in \Lambda^{n-1} V$ cho $\varphi_\omega$ là dạng tuyến tính với $v \wedge \omega = \varphi_\omega(v)\, e_1 \wedge \dots \wedge e_n$. Chứng minh rằng $\omega \mapsto \varphi_\omega$ là một đẳng cấu $\Lambda^{n-1} V \to V^*$.
:::

::: exercise exr:wedge-charpoly {level=3}
Cho $A$ là một ma trận cỡ $n \times n$.

1. Chứng minh rằng các phần tử đường chéo của $C_k(A)$ là các định thức con chính $\det A[S, S]$, nên $\operatorname{tr} C_k(A)$ là tổng của chúng.
2. Chứng minh rằng $\det(tI - A) = \sum_{k=0}^{n} (-1)^k \operatorname{tr} C_k(A) \; t^{n-k}$, với $C_0(A) = [1]$.
3. Nếu $A$ là ma trận tam giác với đường chéo $\lambda_1, \dots, \lambda_n$, chứng minh rằng $\operatorname{tr} C_k(A)$ là tổng các tích $\lambda_{s_1} \cdots \lambda_{s_k}$ trên các tập $k$ phần tử $S$.
:::

::: exercise exr:wedge-compound-det {level=3}
Cho $A$ là một ma trận phức cỡ $n \times n$ và $1 \le k \le n$. Chứng minh rằng $\det C_k(A) = (\det A)^{\binom{n-1}{k-1}}$. Kiểm tra điều này trên @fig:wedge-compound. Gợi ý: theo @thm:inv-triangularization, $A = P T P^{-1}$ với $T$ tam giác trên, và $C_k$ bảo toàn tích. Chứng minh rằng $C_k(T)$ là tam giác trên khi các tập $S$ được xếp theo thứ tự từ điển.
:::

::: exercise exr:wedge-forms-r3 {level=4 source=flanders1963}
Một dạng vi phân bậc $k$ trên $\mathbb{R}^3$ là một trường $\omega(x) = \sum_S f_S(x)\, dx_S$ gồm các phần tử của $\Lambda^k (\mathbb{R}^3)^*$ có các hệ số là hàm trơn, và đạo hàm ngoài là $d\omega = \sum_S \sum_i \partial_i f_S \, dx_i \wedge dx_S$. Hãy đọc các chương đầu của sách của Flanders và chứng minh:

1. Qua $f\, dx_1 + g\, dx_2 + h\, dx_3 \leftrightarrow (f, g, h)$ và toán tử sao Hodge, $d$ trên các dạng bậc 0, 1 và 2 trở thành gradient, rot và độ phân kỳ.
2. $d(d\omega) = 0$ với mọi dạng, và điều này cho $\operatorname{curl} \operatorname{grad} = 0$ và $\operatorname{div} \operatorname{curl} = 0$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao $u \wedge v$ trong $\mathbb{R}^3$ mang cùng thông tin như tích có hướng $u \times v$, và vì sao chỉ có tích ngoài là có nghĩa trong $\mathbb{R}^4$. Dùng @fig:wedge-hodge và @pit:wedge-cross-only-3.
- A1 định nghĩa định thức bằng ba quy tắc và chứng minh quy tắc nhân bằng các ma trận sơ cấp. Chương này định nghĩa nó qua tác động trên $\Lambda^n V$. Hãy thảo luận xem bạn sẽ dạy định nghĩa nào trước, và mỗi định nghĩa làm cho điều gì trở nên dễ dàng.
- Dự án nhỏ: làm một mô hình bằng giấy của một hình bình hành trong không gian và ba cái bóng của nó, như trong @fig:wedge-projections, và kiểm tra $|u \wedge v|^2 = \sum_{i<j} p_{ij}^2$ bằng thước.
