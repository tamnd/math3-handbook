---
title: Lời giải
source: content/A2-advanced-linear-algebra/12-exterior-algebra/solutions.md
source_hash: "05694983"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wedge-multilinear
1. Cả hai đều thay phiên. Tích hỗn tạp là $\det[u \; v \; w]$, bằng 0 khi hai vectơ bằng nhau, và $u \times u = 0$ theo @def:cross-product.
2. $f(e_3, e_1, e_2) = 2$, vì chu trình $(1\,2\,3) \mapsto (3\,1\,2)$ gồm hai phép hoán đổi. $f(e_1 + e_2, e_2, e_3) = f(e_1, e_2, e_3) + f(e_2, e_2, e_3) = 2 + 0 = 2$.
3. Mọi dạng 3-tuyến tính: $2^3 = 8$. Các dạng thay phiên: 0, vì ba vectơ của $F^2$ luôn phụ thuộc tuyến tính.
:::

::: answer chk:wedge-powers
1. $e_1 \wedge e_2 + 3\, e_1 \wedge e_3 + e_2 \wedge e_3$. Số hạng $-2\, e_3 \wedge e_1$ trở thành $+2\, e_1 \wedge e_3$, và $-e_3 \wedge e_2$ trở thành $e_2 \wedge e_3$.
2. $1, 5, 10, 10, 5, 1$.
3. $+e_1 \wedge e_2 \wedge e_3 \wedge e_4$: thứ tự $4, 2, 1, 3$ có bốn cặp $(4, 2)$, $(4, 1)$, $(4, 3)$ và $(2, 1)$ sai thứ tự, nên bốn phép hoán đổi sắp xếp được nó.
:::

::: answer chk:wedge-determinant
1. $T e_1 = e_1$ và $T e_2 = e_1 + 2 e_2$, nên $T e_1 \wedge T e_2 = 2\, e_1 \wedge e_2$ và $\det T = 2$.
2. $C_2(A)$ có cỡ $3 \times 3$, và $C_3(A)$ là ma trận cỡ $1 \times 1$ là $[\det A]$.
3. Các định thức con cỡ $2 \times 2$ của $A$ trên các cột $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ là $1$, $1$ và $-1$, và các định thức con của $B = A^{\mathsf T}$ trên cùng các hàng bằng chúng. Vậy $\det(AB) = 1 + 1 + 1 = 3$. Tính trực tiếp, $AA^{\mathsf T} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ có định thức 3.
:::

::: answer chk:wedge-algebra
1. $e_1 \wedge e_2 \wedge e_3 + e_2 \wedge e_3 \wedge e_4$, vì $e_4 \wedge e_2 \wedge e_3$ cần hai phép hoán đổi.
2. Các cặp $(2, 1)$, $(4, 1)$ và $(4, 3)$ sai thứ tự, nên $e_{\{2, 4\}} \wedge e_{\{1, 3\}} = -e_1 \wedge e_2 \wedge e_3 \wedge e_4$.
3. Không. $(1, 1, 0) \wedge (0, 1, 1) = e_1 \wedge e_2 + e_1 \wedge e_3 + e_2 \wedge e_3$, và tích ngoài của nó với $e_1 - e_3$ là $-e_{123} + e_{123} = 0$. Thật vậy $(1, 0, -1) = (1, 1, 0) - (0, 1, 1)$.
4. $2^5 = 32$, và phần chẵn có $1 + 10 + 5 = 16$.
:::

::: answer chk:wedge-plucker
1. $(p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}) = (0, 1, 1, 1, 1, 0)$, và $0 \cdot 0 - 1 \cdot 1 + 1 \cdot 1 = 0$.
2. Phần tử thứ nhất: nó là $e_1 \wedge (e_2 + e_3 + e_4)$, và hệ thức của nó là $0 - 0 + 0 = 0$. Phần tử thứ hai có $p_{13} = p_{24} = 1$, và hệ thức cho $0 - 1 + 0 = -1 \ne 0$.
3. Tất cả chúng đều được nhân với 3, theo phần 1 của @prop:wedge-subspace.
:::

::: answer chk:wedge-volume
1. Ma trận Gram là $\begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$ với định thức 6. Tích ngoài là $-e_1 \wedge e_2 - 2\, e_1 \wedge e_3 - e_2 \wedge e_3$, và $1 + 4 + 1 = 6$. Diện tích là $\sqrt 6$.
2. $\star e_1 = e_2 \wedge e_3 \wedge e_4$, và $\star (e_1 \wedge e_3) = -e_2 \wedge e_4$, vì $e_1 \wedge e_3 \wedge e_2 \wedge e_4 = -\mathrm{vol}$.
3. Trên $\Lambda^1 \mathbb{R}^4$, $\star \star = (-1)^{1 \cdot 3} = -\mathrm{id}$. Trên $\Lambda^2 \mathbb{R}^4$, $\star \star = (-1)^{2 \cdot 2} = \mathrm{id}$.
:::

::: answer chk:wedge-symmetric
1. $\dim S^2 F^3 = \binom{4}{2} = 6$ và $\dim S^3 F^2 = \binom{4}{3} = 4$. Cơ sở của $S^2 F^3$ là $e_1^2, e_1 e_2, e_1 e_3, e_2^2, e_2 e_3, e_3^2$.
2. $\begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix}$: số hạng $4 x_1 x_2$ được chia đều cho hai vị trí ngoài đường chéo.
3. $M = \begin{bmatrix} 1 & 1 \\ 1 & 3 \end{bmatrix} + \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$.
:::

## Bài tập

::: solution exr:wedge-compute
1. $e_1 \wedge e_3 - e_1 \wedge e_4 + e_2 \wedge e_3 - e_2 \wedge e_4$.
2. Trước hết $(e_1 + 2e_3) \wedge (e_2 + e_3) = e_1 \wedge e_2 + e_1 \wedge e_3 - 2\, e_2 \wedge e_3$. Tích ngoài với $e_1$ triệt tiêu hai số hạng đầu và cho $-2\, e_2 \wedge e_3 \wedge e_1 = -2\, e_{123}$. Tích ngoài với $-e_4$ cho $-e_{124} - e_{134} + 2\, e_{234}$. Kết quả là $-2\, e_{123} - e_{124} - e_{134} + 2\, e_{234}$, trong đó $e_{ijk} = e_i \wedge e_j \wedge e_k$.
3. Các số hạng $e_1 \wedge e_1 \wedge e_2$ và $e_2 \wedge e_1 \wedge e_2$ bằng 0, nên kết quả là $e_{134} + e_{234}$.
:::

::: solution exr:wedge-alternating-check
1. Song tuyến tính và thay phiên: $u_1 u_2 - u_2 u_1 = 0$.
2. Song tuyến tính và đối xứng, không thay phiên: $u = v = e_1 + e_2$ cho 2.
3. Song tuyến tính, vì tích ma trận là song tuyến tính, và thay phiên, vì $AA - AA = 0$.
4. Tam tuyến tính, vì tích có hướng là song tuyến tính. Không thay phiên: $e_1 \times (e_1 \times e_2) = e_1 \times e_3 = -e_2 \ne 0$. Ánh xạ bằng 0 khi $v = w$, nhưng tính thay phiên đòi hỏi giá trị 0 tại mọi cặp đối số bằng nhau.
5. Song tuyến tính, vì đạo hàm là tuyến tính, và thay phiên: $p p' - p' p = 0$.
:::

::: solution exr:wedge-dims
1. $1, 6, 15, 20, 15, 6, 1$, với tổng $2^6 = 64$. Lớn nhất là $\Lambda^3 V$.
2. $\binom{7}{2} = 21$ và $\binom{8}{3} = 56$.
3. $36 = 21 + 15$, đúng như @prop:wedge-tensor-square nói khi $1 + 1 \ne 0$. Các số chiều khớp nhau trên mọi trường.
:::

::: solution exr:wedge-independence-test
1. $\omega = (e_1 + e_3) \wedge (e_2 + e_4) = e_1 \wedge e_2 + e_1 \wedge e_4 - e_2 \wedge e_3 + e_3 \wedge e_4$.
2. $(1, 1, 1, 1) = v_1 + v_2$, và thật vậy $(v_1 + v_2) \wedge v_1 \wedge v_2 = 0$, nên nó nằm trong bao tuyến tính. Với $w = (1, 1, 0, 0)$ phép tính cho $w \wedge \omega = -e_{123} - e_{124} + e_{134} + e_{234} \ne 0$, nên $w$ không nằm trong bao tuyến tính.
:::

::: solution exr:wedge-cauchy-binet-compute
$AB = \begin{bmatrix} 2 & 3 \\ 1 & 4 \end{bmatrix}$, nên $\det(AB) = 5$. Các định thức con của $A$ trên các cột $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ là $1$, $1$, $2$, và các định thức con của $B$ trên cùng các hàng là $2$, $5$, $-1$. Vậy $1 \cdot 2 + 1 \cdot 5 + 2 \cdot (-1) = 5$. Tích $BA$ có cỡ $3 \times 3$ và đi qua $F^2$, nên trường hợp $k = 3 > 2$ của @cor:wedge-cauchy-binet cho $\det(BA) = 0$.
:::

::: solution exr:wedge-planes-meet
1. Cho $u_1, \dots, u_k$ và $w_1, \dots, w_l$ là các cơ sở. Nếu $x \ne 0$ nằm trong $U \cap W$, thì $x = \sum a_i u_i = \sum b_j w_j$ với các hệ số không đồng thời bằng 0, và $k + l$ vectơ đó phụ thuộc tuyến tính. Ngược lại, một quan hệ phụ thuộc $\sum a_i u_i + \sum b_j w_j = 0$ với các hệ số không đồng thời bằng 0 cho $x = \sum a_i u_i = -\sum b_j w_j$ trong $U \cap W$, và $x \ne 0$ vì mỗi cơ sở là độc lập tuyến tính. Vậy $U \cap W = 0$ khi và chỉ khi $k + l$ vectơ đó độc lập tuyến tính, và @thm:wedge-independence hoàn tất chứng minh.
2. $\omega_U = e_{13} + e_{14} + e_{23} + e_{24}$. Cặp thứ nhất cắt nhau: $e_1 + e_2 + e_3 + e_4$ nằm trong cả hai mặt phẳng, và tích ngoài $\omega_U \wedge (e_1 + e_3) \wedge (e_2 + e_4)$ bằng 0. Với mặt phẳng của $e_1$ và $e_3$, chỉ còn lại $e_{24} \wedge e_{13} = -e_{1234}$, nên hai mặt phẳng chỉ cắt nhau tại 0.
3. Một mặt phẳng với các tọa độ $p_{ij}$ cắt $U$ khi và chỉ khi $\omega \wedge \omega_U = 0$. Với các dấu của @thm:wedge-decomposable điều này là $(-p_{13} + p_{14} + p_{23} - p_{24})\, e_{1234} = 0$, một phương trình tuyến tính $p_{14} + p_{23} - p_{13} - p_{24} = 0$. Với hai mặt phẳng của phần 2, vế trái của nó là $0$ và $-1$.
:::

::: solution exr:wedge-lagrange
1. Vế trái là $\sum_{i, j} u_i^2 v_j^2 - \sum_{i, j} u_i v_i u_j v_j$. Các số hạng với $i = j$ triệt tiêu. Với $i < j$, bốn số hạng còn lại có các chỉ số $i$ và $j$ là $u_i^2 v_j^2 + u_j^2 v_i^2 - 2 u_i v_i u_j v_j = (u_i v_j - u_j v_i)^2$.
2. Vế phải không âm, nên $\langle u, v \rangle^2 \le |u|^2 |v|^2$. Dấu bằng xảy ra khi và chỉ khi mọi $u_i v_j - u_j v_i$ bằng 0, tức là $u \wedge v = 0$, và theo @thm:wedge-independence điều này nghĩa là $u$ và $v$ phụ thuộc tuyến tính.
3. Theo @ex:wedge-cross các tọa độ của $u \times v$ là $p_{23}$, $-p_{13}$ và $p_{12}$, nên $|u \times v|^2$ là vế phải của đẳng thức.
:::

::: solution exr:wedge-hodge-r4
1. $\star e_{12} = e_{34}$, $\star e_{13} = -e_{24}$, $\star e_{14} = e_{23}$, $\star e_{23} = e_{14}$, $\star e_{24} = -e_{13}$, $\star e_{34} = e_{12}$. Chẳng hạn $e_{14} \wedge e_{23} = e_1 \wedge e_4 \wedge e_2 \wedge e_3$ cần hai phép hoán đổi, nên $\varepsilon(\{1, 4\}) = 1$.
2. Ở đây $k(n - k) = 4$, nên $\star \star = \mathrm{id}$, và các trị riêng là $\pm 1$. Một cơ sở ứng với $1$ là $e_{12} + e_{34}$, $e_{13} - e_{24}$, $e_{14} + e_{23}$, và một cơ sở ứng với $-1$ là $e_{12} - e_{34}$, $e_{13} + e_{24}$, $e_{14} - e_{23}$.
3. Đặt $\alpha = \omega$ và $\beta = \star \omega$ trong @eq:wedge-hodge: $\omega \wedge \star \star \omega = \langle \omega, \star \omega \rangle \mathrm{vol}$, và $\star \star \omega = \omega$. Nếu $\star \omega = \omega \ne 0$, thì $\omega \wedge \omega = |\omega|^2 \mathrm{vol} \ne 0$, trong khi một $\omega = u \wedge v$ khả phân có $\omega \wedge \omega = 0$.
:::

::: solution exr:wedge-symmetric-construction
1. Ánh xạ $(v_1, \dots, v_k) \mapsto$ lớp của $v_1 \otimes \dots \otimes v_k$ là $k$-tuyến tính. Một phép hoán đổi hai đối số làm tensor thay đổi một phần tử của $B_k$, nên lớp không đổi, và ánh xạ là đối xứng. Với một $f$ đối xứng, ánh xạ tuyến tính $\tilde L$ trên $V^{\otimes k}$ với $\tilde L(v_1 \otimes \dots \otimes v_k) = f(v_1, \dots, v_k)$ bằng 0 trên các hiệu sinh ra $B_k$, nên nó bằng 0 trên $B_k$, và @thm:quo-universal cho $L$ trên không gian thương. Các lớp của các tensor thuần sinh ra không gian thương, nên $L$ là duy nhất.
2. Một hiệu $u \otimes v - v \otimes u$ là song tuyến tính theo $(u, v)$, nên nó là một tổ hợp của các hiệu ứng với các vectơ cơ sở, và các hiệu này là $0$ và $\pm(e_1 \otimes e_2 - e_2 \otimes e_1)$. Vậy $B_2$ có cơ sở $e_1 \otimes e_2 - e_2 \otimes e_1$, và không gian thương có số chiều $4 - 1 = 3 = \binom{3}{2}$.
:::

::: solution exr:wedge-plucker-proof
1. Ở đây $p_{ij} = u_i v_j - u_j v_i$. Số hạng $u_a v_b u_c v_d$ đến từ $p_{ab} p_{cd}$ với dấu $+$, và từ $p_{ad} p_{bc}$, là tích của $u_a v_d$ và $-u_c v_b$, với dấu $-$. Mười số hạng còn lại triệt tiêu theo cùng cách đó, nên $R = 0$.
2. Nếu bạn hoán đổi $a$ và $b$, ba số hạng trở thành $-p_{ab} p_{cd}$, $-p_{ad} p_{bc}$ và $+p_{ac} p_{bd}$, nên $R$ đổi dấu. Các phép hoán đổi $b$ và $c$ và hoán đổi $c$ và $d$ cũng làm đổi dấu, và ba phép hoán đổi này sinh ra mọi hoán vị.
3. Hệ số của $e_i \wedge e_j$ trong $u \wedge v$ là $p_{ai} p_{bj} - p_{aj} p_{bi}$. Nếu $i$ và $j$ không thuộc $\{a, b\}$, thì $R(a, b, i, j) = 0$ theo phần 2, và với $p_{ab} = 1$ nó nói rằng $p_{ij} = p_{ai} p_{bj} - p_{aj} p_{bi}$. Nếu $i = a$, hệ số là $p_{aa} p_{bj} - p_{aj} p_{ba} = p_{aj}$, và nếu $i = b$, nó là $p_{ab} p_{bj} - p_{aj} p_{bb} = p_{bj}$. Trường hợp $j \in \{a, b\}$ là tương tự.
4. Theo phần 4 của @prop:wedge-product-rules, một số hạng có chỉ số lặp lại bằng 0. Sáu số hạng cho $e_a \wedge e_b \wedge e_c \wedge e_d$: các cặp $\{a, b\}$ và $\{c, d\}$ theo cả hai thứ tự với dấu $+$, các cặp $\{a, c\}$ và $\{b, d\}$ với dấu $-$, và các cặp $\{a, d\}$ và $\{b, c\}$ với dấu $+$. Tổng là $2 R(a, b, c, d)$.
:::

::: solution exr:wedge-inner-proof
Định thức của ma trận ứng với cặp đã hoán đổi là định thức của ma trận chuyển vị, nên $B$ đối xứng theo @prop:det-transpose. Với các tập $S$ và $T$ có $k$ phần tử, ma trận $[\langle e_{s_i}, e_{t_j} \rangle]$ là ma trận đơn vị nếu $S = T$. Nếu $S \ne T$, có một $s_i$ không thuộc $T$, và hàng $i$ bằng không. Vậy $B(e_S, e_T)$ bằng 1 khi $S = T$ và bằng 0 trong các trường hợp còn lại. Trong tọa độ của cơ sở $e_S$, $B$ là tích vô hướng của A1, nên nó xác định dương.
:::

::: solution exr:wedge-hodge-unique
Viết $\gamma = \sum_T c_T e_T$ trên các tập $T$ có $n - k$ phần tử. Với một tập $S$ có $k$ phần tử, $e_S \wedge e_T$ bằng 0 trừ khi $T = S'$, nên $e_S \wedge \gamma = \varepsilon(S)\, c_{S'} \, \mathrm{vol} = 0$, và $c_{S'} = 0$. Mọi $T$ đều là $S'$ với $S = T'$, nên $\gamma = 0$. Nếu hai ánh xạ cùng thỏa @eq:wedge-hodge, thì với mỗi $\beta$ hiệu $\gamma$ của các giá trị của chúng có $\alpha \wedge \gamma = 0$ với mọi $\alpha$, nên hai ánh xạ trùng nhau.
:::

::: solution exr:wedge-lean-finrank
1. Với `import Mathlib`:
```lean
example : Module.finrank ℚ (⋀[ℚ]^2 (Fin 4 → ℚ)) = 6 := by
  rw [exteriorPower.finrank_eq, Module.finrank_fin_fun]
  rfl
```
Sau hai lần viết lại, mục tiêu là `Nat.choose 4 2 = 6`, mà `rfl` đóng lại bằng tính toán.
2. Nó kiểm tra công thức $\dim \Lambda^k V = \binom{n}{k}$ với $n = 4$ và $k = 2$. Nó không nêu tên cơ sở $e_S$.
:::

::: solution exr:wedge-lean-dependent
```lean
example {M N : Type*} [AddCommGroup M] [Module ℚ M] [AddCommGroup N] [Module ℚ N]
    (f : M [⋀^Fin 3]→ₗ[ℚ] N) (v : Fin 3 → M) (h : ¬ LinearIndependent ℚ v) : f v = 0 :=
  f.map_linearDependent v h
```
Đây là phần 4 của @prop:wedge-alternating-rules. Mathlib phát biểu bổ đề cho một vành không có ước của không (`IsDomain`) và một đích không xoắn (`IsTorsionFree`). Chứng minh thu được $g\, f(v) = 0$ với một hệ số khác không $g$ của một quan hệ phụ thuộc, và nó phải giản ước $g$.
:::

::: solution exr:wedge-go-volume
1. Một phép thử dùng `math/rand` lấy các phần tử theo phân phối đều trên $[-s, s]$ và ghi lại $|a - b| / a$ với $a$ = `Norm(WedgeVectors(u, v, w))` và $b$ = `GramVolume(u, v, w)`. Trong một lần chạy với 1000 bộ ba, hiệu tương đối lớn nhất vào khoảng $1.5 \cdot 10^{-14}$ với $s = 1$ và khoảng $3 \cdot 10^{-13}$ với $s = 10^6$. Co giãn các vectơ theo $s$ nhân cả hai giá trị với $s^3$, nên bản thân tỉ lệ không quan trọng. Các hiệu lớn nhất đến từ những bộ ba gần phụ thuộc tuyến tính, khi định thức Gram mất chữ số do triệt tiêu.
2. Trong một lần chạy với 1000 mặt phẳng, giá trị lớn nhất của `PluckerRelation` vào khoảng $3 \cdot 10^{-16}$, cỡ của một sai số làm tròn.
:::

::: hint exr:wedge-n-minus-one
Ánh xạ $v \mapsto v \wedge \omega$ tuyến tính theo $v$ và nhận giá trị trong đường thẳng $\Lambda^n V$, nên $\varphi_\omega$ là một dạng tuyến tính, và nó tuyến tính theo $\omega$. Nó là đơn ánh: với $\omega = \sum_T c_T e_T$, $e_i \wedge \omega = \pm c_{T} e_{1 \cdots n}$ với tập $T$ thiếu $i$, nên $\varphi_\omega = 0$ buộc mọi $c_T = 0$. Cả hai không gian đều có số chiều $n$, nên nó là một đẳng cấu. Với $\omega \ne 0$ cho $U = \ker \varphi_\omega$, có số chiều $n - 1$, với một cơ sở $u_1, \dots, u_{n-1}$, và cho $\eta = u_1 \wedge \dots \wedge u_{n-1} \ne 0$. Khi đó $\varphi_\eta$ là một dạng khác không bằng 0 trên $U$, nên $\varphi_\eta = c\, \varphi_\omega$ với $c \ne 0$, và $\omega = c^{-1} \eta$.
:::

::: hint exr:wedge-charpoly
Với phần 1, phần tử của $C_k(A)$ ở hàng $S$ và cột $S$ là $\det A[S, S]$ theo @prop:wedge-compound. Với phần 2, cột $j$ của $tI - A$ là $t e_j - a_j$. Khai triển định thức nhờ tính tuyến tính theo từng cột. Với mỗi tập $S$, chọn $-a_j$ khi $j \in S$ và $t e_j$ khi $j \notin S$. Khai triển theo các cột $t e_j$ còn lại $t^{n - k} (-1)^k \det A[S, S]$. Với phần 3, $A[S, S]$ là ma trận tam giác với đường chéo $\lambda_s$, $s \in S$.
:::

::: hint exr:wedge-compound-det
$\det C_k(A) = \det C_k(P) \det C_k(T) \det C_k(P)^{-1} = \det C_k(T)$. Nếu $s_i > r_i$ với một $i$ nào đó, các hàng $s_i, \dots, s_k$ và các cột $r_1, \dots, r_i$ của $T[S, R]$ tạo thành một khối số không cỡ $(k - i + 1) \times i$, và $(k - i + 1) + i > k$ buộc $\det T[S, R] = 0$. Vậy một phần tử khác không có $s_i \le r_i$ với mọi $i$, và khi đó $S$ đứng trước $R$ hoặc bằng nó trong thứ tự từ điển. Phần tử đường chéo ứng với $S$ là $\prod_{s \in S} \lambda_s$, và mỗi chỉ số nằm trong $\binom{n-1}{k-1}$ tập $S$. Với @fig:wedge-compound, $(-7)^{\binom{2}{1}} = 49$.
:::

::: hint exr:wedge-forms-r3
Nguồn: H. Flanders, Differential Forms with Applications to the Physical Sciences [@flanders1963], các chương về đại số ngoài và về đạo hàm ngoài. Với $d(d\omega) = 0$, các đạo hàm cấp hai $\partial_i \partial_j f$ đối xứng theo $i$ và $j$ trong khi $dx_i \wedge dx_j$ thay phiên, nên các số hạng triệt tiêu nhau từng cặp.
:::
