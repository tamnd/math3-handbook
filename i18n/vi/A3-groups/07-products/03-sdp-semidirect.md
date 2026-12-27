---
title: Tích nửa trực tiếp
source: content/A3-groups/07-products/03-sdp-semidirect.md
source_hash: "4f141994"
translator: agent
reviewed_by: ""
---

Nhóm $S_3$ có nhóm con chuẩn tắc $N = A_3 = \langle (1\ 2\ 3) \rangle$ và nhóm con $H = \langle (1\ 2) \rangle$. Chúng giao nhau tại $\{e\}$ và $NH = S_3$, nhưng $H$ không chuẩn tắc, nên $S_3$ không phải là tích trực tiếp của chúng. Tuy vậy, mọi phần tử của $S_3$ là một tích $nh$ theo đúng một cách, và ta có thể nhân các tích như vậy. Chuyển $h_1$ sang phải qua $n_2$:
$$ (n_1 h_1)(n_2 h_2) = n_1 (h_1 n_2 h_1^{-1}) \, h_1 h_2 . $$ {#eq:sdp-move}
Vì $N$ chuẩn tắc, $h_1 n_2 h_1^{-1}$ nằm trong $N$. Vậy tích được xác định khi ta biết $N$, $H$ và cách $H$ tác động lên $N$ bằng phép liên hợp. Trong $S_3$, chuyển vị đảo ngược 3-chu trình: $(1\ 2)(1\ 2\ 3)(1\ 2)^{-1} = (1\ 3\ 2)$. Đây là tam giác ngoài bị đảo chiều trong khung bên phải của @fig:sdp-opening. Mục này xây một tích từ một tác động bất kỳ như vậy.

## Phần bù

::: definition def:sdp-complement (Phần bù)
Cho $N$ là một nhóm con chuẩn tắc của nhóm $G$. Một **phần bù** của $N$ là một nhóm con $H$ của $G$ với $N \cap H = \{e\}$ và $NH = G$.
:::

::: lean def:sdp-complement
:::

Nếu $H$ là một phần bù của $N$, thì mọi phần tử của $G$ là một tích $nh$ với $n \in N$ và $h \in H$ theo đúng một cách. Nếu $n_1 h_1 = n_2 h_2$, thì $n_2^{-1} n_1 = h_2 h_1^{-1}$ nằm trong $N \cap H = \{e\}$. Ánh xạ $G/N \to H$ biến lớp kề $nhN = hN$ thành $h$ được định nghĩa tốt, và nó là một đẳng cấu. Vậy một phần bù là một bản sao của $G/N$ nằm trong $G$.

Với mỗi $h \in H$, phép liên hợp bởi $h$ (@def:hom-conjugation) biến $N$ thành $N$, vì $N$ chuẩn tắc. Thu hẹp của nó
$$ \varphi_h \colon N \to N, \qquad \varphi_h(n) = h n h^{-1} $$
là một tự đẳng cấu của $N$. Hơn nữa $\varphi_{h_1 h_2} = \varphi_{h_1} \circ \varphi_{h_2}$, nên $h \mapsto \varphi_h$ là một đồng cấu từ $H$ vào $\operatorname{Aut}(N)$. Với ký hiệu này, @eq:sdp-move thành $(n_1 h_1)(n_2 h_2) = n_1 \varphi_{h_1}(n_2) \, h_1 h_2$.

## Phép dựng

Bây giờ ta bắt đầu từ hai nhóm và một đồng cấu, rồi xây nhóm.

::: definition def:sdp-semidirect (Tích nửa trực tiếp)
Cho $N$ và $H$ là các nhóm, và cho $\varphi \colon H \to \operatorname{Aut}(N)$, $h \mapsto \varphi_h$, là một đồng cấu. **Tích nửa trực tiếp** $N \rtimes_\varphi H$ là tập $N \times H$ với phép nhân
$$ (n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), \ h_1 h_2) . $$ {#eq:sdp-semidirect}
:::

::: lean def:sdp-semidirect
:::

Nếu mọi $\varphi_h$ đều là ánh xạ đồng nhất, thì @eq:sdp-semidirect là phép nhân của @def:sdp-direct-product, và $N \rtimes_\varphi H = N \times H$. Ký hiệu $\rtimes$ ghép $\times$ với tam giác của $N \trianglelefteq G$, và mũi của tam giác nằm về phía thừa số chuẩn tắc $N$. Khi $\varphi$ rõ từ ngữ cảnh, ta viết $N \rtimes H$.

::: theorem thm:sdp-semidirect-group (Tích nửa trực tiếp là một nhóm)
Cho $G = N \rtimes_\varphi H$. Khi đó

1. $G$ là một nhóm, với phần tử đơn vị $(e, e)$ và $(n, h)^{-1} = (\varphi_{h^{-1}}(n^{-1}), h^{-1})$;
2. $\hat N = \{(n, e)\}$ là một nhóm con chuẩn tắc đẳng cấu với $N$, và $\hat H = \{(e, h)\}$ là một nhóm con đẳng cấu với $H$ và là một phần bù của $\hat N$;
3. phép liên hợp bởi $(e, h)$ tác động lên $\hat N$ bằng $\varphi_h$: $(e, h)(n, e)(e, h)^{-1} = (\varphi_h(n), e)$.
:::

::: proof
Để kiểm tra tính kết hợp, nhân ba phần tử theo cả hai cách:
$$ \big((n_1, h_1)(n_2, h_2)\big)(n_3, h_3) = (n_1 \varphi_{h_1}(n_2) \varphi_{h_1 h_2}(n_3), \ h_1 h_2 h_3) , $$
$$ (n_1, h_1)\big((n_2, h_2)(n_3, h_3)\big) = (n_1 \varphi_{h_1}(n_2 \varphi_{h_2}(n_3)), \ h_1 h_2 h_3) . $$
Vì $\varphi_{h_1}$ là một đồng cấu, $\varphi_{h_1}(n_2 \varphi_{h_2}(n_3)) = \varphi_{h_1}(n_2) \varphi_{h_1}(\varphi_{h_2}(n_3))$. Vì $\varphi$ là một đồng cấu, $\varphi_{h_1} \circ \varphi_{h_2} = \varphi_{h_1 h_2}$. Vậy hai kết quả bằng nhau. Phần tử $(e, e)$ là phần tử đơn vị, vì $\varphi_e$ là ánh xạ đồng nhất và $\varphi_h(e) = e$. Về phần tử nghịch đảo,
$$ (n, h)(\varphi_{h^{-1}}(n^{-1}), h^{-1}) = (n \varphi_h(\varphi_{h^{-1}}(n^{-1})), e) = (n n^{-1}, e) = (e, e) , $$
và trong một tập có phép nhân kết hợp và phần tử đơn vị, một nghịch đảo phải là nghịch đảo hai phía khi mọi phần tử đều có nghịch đảo phải.

Ánh xạ $(n, h) \mapsto h$ là một đồng cấu từ $G$ lên $H$, theo thành phần thứ hai của @eq:sdp-semidirect. Hạt nhân của nó là $\hat N$, nên $\hat N$ chuẩn tắc. Trên $\hat N$ phép nhân là $(n_1, e)(n_2, e) = (n_1 n_2, e)$, và trên $\hat H$ nó là $(e, h_1)(e, h_2) = (e, h_1 h_2)$. Vậy đây là các nhóm con đẳng cấu với $N$ và $H$. Chúng giao nhau tại $(e, e)$, và $(n, e)(e, h) = (n, h)$, nên $\hat N \hat H = G$. Cuối cùng,
$$ (e, h)(n, e) = (\varphi_h(n), h) = (\varphi_h(n), e)(e, h) , $$
đó là khẳng định thứ ba.
:::

::: lean thm:sdp-semidirect-group
:::

Phép dựng đi ngược lại phép phân tích ở phần đầu của mục.

::: theorem thm:sdp-internal-semidirect (Nhóm có một phần bù)
Cho $N$ là một nhóm con chuẩn tắc của $G$ có một phần bù $H$, và đặt $\varphi_h(n) = h n h^{-1}$. Khi đó ánh xạ $N \rtimes_\varphi H \to G$, $(n, h) \mapsto nh$, là một đẳng cấu.
:::

::: proof
Ánh xạ là một song ánh, theo tính duy nhất của phân tích $g = nh$. Nó là một đồng cấu theo @eq:sdp-move: tích $(n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), h_1 h_2)$ được biến thành $n_1 h_1 n_2 h_1^{-1} h_1 h_2 = (n_1 h_1)(n_2 h_2)$.
:::

::: lean thm:sdp-internal-semidirect
:::

Vậy một nhóm có nhóm con chuẩn tắc $N$ và phần bù $H$ được xác định sai khác đẳng cấu bởi $N$, $H$ và tác động của $H$ lên $N$. Tích trực tiếp là trường hợp mọi $\varphi_h$ đều là ánh xạ đồng nhất, tức là khi $H$ cũng chuẩn tắc (@exr:sdp-projection).

## Tính toán trong một tích nửa trực tiếp

Một chương trình có thể nhân trong $N \rtimes_\varphi H$ từ các bảng của $N$ và $H$ và một bảng các tự đẳng cấu $\varphi_h$.

::: algorithm alg:sdp-multiply (Phép nhân trong một tích nửa trực tiếp)
Đầu vào: các bảng Cayley của $N$ và $H$, một bảng $\Phi$ với $\Phi[h][n] = \varphi_h(n)$, và hai cặp $(n_1, h_1)$ và $(n_2, h_2)$. Đầu ra: tích của chúng.

1. Tra $m = \Phi[h_1][n_2]$, tức ảnh $\varphi_{h_1}(n_2)$.
2. Trả về $(n_1 m, \ h_1 h_2)$, với cả hai tích được đọc từ các bảng.
:::

```go file=examples/A3/products/products.go region=multiply
n := s.N[x.N][s.Phi[x.H][y.N]] // n1 phi_h1(n2)
h := s.H[x.H][y.H]             // h1 h2
return Pair{n, h}
```

Gói `products` kiểm tra rằng một bảng $\Phi$ là một tác động bằng tự đẳng cấu trước khi nó xây nhóm. Chẳng hạn, $h \mapsto \mu_{2^h}$, phép nhân với $2^h$, không phải là một tác động của $\mathbb{Z}/2$ lên $\mathbb{Z}/7$, vì $\mu_2 \circ \mu_2 = \mu_4$ không phải là ánh xạ đồng nhất. Các phép kiểm thử xây $\mathbb{Z}/n \rtimes \mathbb{Z}/2$ với $n \leq 10$ và so sánh nó với nhóm nhị diện, như trong kết quả tiếp theo.

## Ví dụ

::: proposition prop:sdp-dihedral (Nhóm nhị diện)
Cho $n \geq 3$, và cho $\mathbb{Z}/2 = \{0, 1\}$ tác động lên $\mathbb{Z}/n$ bởi $\varphi_1(x) = -x$. Khi đó $D_n \cong \mathbb{Z}/n \rtimes_\varphi \mathbb{Z}/2$.
:::

::: proof
Trong $D_n$, nhóm con $N = \langle r \rangle$ của các phép quay có chỉ số 2, nên nó chuẩn tắc theo @prop:hom-index-two. Nhóm con $H = \{e, s\}$ giao với nó tại $\{e\}$, vì $s$ không phải là một phép quay, và $|N| \cdot |H| = 2n$. Vậy $H$ là một phần bù của $N$. Theo @prop:grp-dihedral-relations, $s r^k s^{-1} = r^{-k}$. Qua đẳng cấu $\mathbb{Z}/n \to N$, $k \mapsto r^k$, phép liên hợp bởi $s$ trở thành $k \mapsto -k$. Bây giờ áp dụng @thm:sdp-internal-semidirect.
:::

@fig:sdp-dihedral-twist cho thấy tác động này với tam giác. Phép phản xạ $s$ là một tấm gương, và trong gương một phép quay ngược chiều kim đồng hồ trở thành một phép quay cùng chiều kim đồng hồ.

::: figure fig:sdp-dihedral-twist {fig=a3-sdp-dihedral-twist width=0.9}
Trái: phép quay $r$ di chuyển các đỉnh của tam giác ngược chiều kim đồng hồ, $p_1 \to p_2 \to p_3$. Phải: sau khi liên hợp bởi phép phản xạ $s$ qua đường nét đứt, phép quay di chuyển chúng cùng chiều kim đồng hồ, $p_1 \to p_3 \to p_2$. Vậy $s r s^{-1} = r^{-1}$, và $\mathbb{Z}/2$ tác động lên $\mathbb{Z}/3$ bởi $x \mapsto -x$.
:::

::: example ex:sdp-examples (Tích nửa trực tiếp)
1. *Nhóm đối xứng.* Với $n \geq 2$, $A_n$ chuẩn tắc trong $S_n$ (@def:alt-alternating-group), và $\langle (1\ 2) \rangle$ là một phần bù, vì $(1\ 2)$ lẻ. Vậy $S_n \cong A_n \rtimes \mathbb{Z}/2$, trong đó $\mathbb{Z}/2$ tác động lên $A_n$ bằng phép liên hợp với $(1\ 2)$. Với $n = 3$ đây lại là $D_3$.
2. *Nhóm afin của $\mathbb{Z}/p$.* Cho $p$ là một số nguyên tố. Các ánh xạ $f_{a,b}(x) = ax + b$ của $\mathbb{Z}/p$, với $a \in U(p)$ và $b \in \mathbb{Z}/p$, lập thành một nhóm với phép hợp thành:
$$ f_{a_1, b_1} \circ f_{a_2, b_2} = f_{a_1 a_2, \ a_1 b_2 + b_1} . $$
Viết $f_{a,b}$ thành cặp $(b, a)$. Khi đó quy tắc trở thành $(b_1, a_1)(b_2, a_2) = (b_1 + a_1 b_2, a_1 a_2)$, đó là @eq:sdp-semidirect cho $\mathbb{Z}/p \rtimes U(p)$ với $\varphi_a = \mu_a$, phép nhân với $a$. Các phép tịnh tiến $f_{1,b}$ lập thành thừa số chuẩn tắc, và các ánh xạ $f_{a,0}$ lập thành một phần bù. Nhóm có cấp $p(p-1)$. @fig:sdp-affine-line cho thấy ba trong 20 phần tử của nó với $p = 5$.
3. *Các phép đẳng cự của mặt phẳng.* Cho $E$ là tập các ánh xạ $x \mapsto Ax + b$ của $\mathbb{R}^2$, với $A$ là một ma trận trực giao (@def:orthogonal-matrix) và $b \in \mathbb{R}^2$. Chúng bảo toàn khoảng cách. Phép hợp thành cho
$$ A_1(A_2 x + b_2) + b_1 = A_1 A_2 x + (A_1 b_2 + b_1) , $$
cùng dạng như trong nhóm afin. Vậy $E \cong \mathbb{R}^2 \rtimes \mathrm{O}(2)$, trong đó $\mathrm{O}(2)$ tác động lên nhóm $\mathbb{R}^2$ các phép tịnh tiến bởi $\varphi_A(b) = Ab$. Các phép tịnh tiến lập thành thừa số chuẩn tắc. Liên hợp phép tịnh tiến theo $b$ với $x \mapsto Ax$ cho phép tịnh tiến theo $Ab$. @fig:sdp-plane-isometries cho thấy một phần tử. Tập G2 chứng minh rằng mọi ánh xạ của mặt phẳng bảo toàn khoảng cách đều có dạng này.
:::

::: figure fig:sdp-affine-line {fig=a3-sdp-affine-line width=0.95}
Ba phần tử của nhóm afin của $\mathbb{Z}/5$, với một mũi tên từ $x$ đến ảnh của nó. Phép tịnh tiến $x \mapsto x + 1$ là một 5-chu trình. Phép nhân $x \mapsto 2x$ giữ cố định 0 và là một 4-chu trình trên các phần tử còn lại. Ánh xạ $x \mapsto 2x + 1$ giữ cố định 4 và di chuyển các phần dư còn lại theo 4-chu trình $(0\ 1\ 3\ 2)$.
:::

::: figure fig:sdp-plane-isometries {fig=a3-sdp-plane-isometries width=0.65}
Phép đẳng cự $x \mapsto Ax + b$ với $A$ là phép quay một phần tư vòng và $b = (3, 1)$. Lá cờ $x$ trước hết được quay quanh gốc tọa độ (nét đứt) rồi được dịch theo $b$.
:::

::: check chk:sdp-semidirect
1. Trong $\mathbb{Z}/7 \rtimes \mathbb{Z}/3$ với $\varphi_1 = \mu_2$, tính $(1, 1)(3, 1)$ và $(3, 1)(1, 1)$.
2. Trong nhóm afin của $\mathbb{Z}/5$, tìm nghịch đảo của $x \mapsto 2x + 1$.
3. Với những $a \in U(9)$ nào thì $h \mapsto \mu_{a^h}$ là một tác động của $\mathbb{Z}/3$ lên $\mathbb{Z}/9$?
:::
