---
title: Tóm tắt
source: content/G4-manifolds/08-forms-on-manifolds/summary.md
source_hash: "621489d7"
translator: agent
reviewed_by: ""
---

- Một $k$-tensor thay phiên trên một không gian vectơ đổi dấu khi đổi chỗ hai đối số (@def:dfm-alternating-tensor). Tích ngoài của các đối vectơ là định thức của các giá trị của chúng @eq:dfm-wedge-det. Các tích ngoài $dx^{i_1} \wedge \dots \wedge dx^{i_k}$ với $i_1 < \dots < i_k$ tạo thành một cơ sở của $\Lambda^k(V^*)$, có số chiều $\binom{n}{k}$ (@prop:dfm-wedge-basis). Phép nhân trong $i_v$ đặt $v$ vào vị trí đầu tiên (@def:dfm-interior-product), và nó là một phản đạo hàm (@eq:dfm-interior-antiderivation).
- Một $k$-dạng trên một đa tạp $M$ là một lát cắt trơn của $\Lambda^kT^*M$ (@def:dfm-k-form). Trong một bản đồ, nó là $\sum_I \omega_I \, dx^I$, và các thành phần của nó thay đổi theo @eq:dfm-basis-change. Dạng diện tích của $S^2$ là $\omega_p(v, w) = \det(p, v, w)$, tức là $\sin\varphi \, d\varphi \wedge d\theta$ trong tọa độ cầu. Các dạng cũng sống trên $T^2$, $\mathbb{R}P^2$ và $SO(3)$.
- Một ánh xạ trơn $F$ kéo lùi các dạng (@def:dfm-pullback). Phép kéo lùi tuyến tính và giao hoán với tích ngoài. Với một ánh xạ giữa các đa tạp $n$ chiều, nó nhân một dạng bậc cao nhất với định thức Jacobi (@prop:dfm-top-pullback). Ánh xạ Hopf kéo lùi dạng diện tích của $S^2$ thành $-4(dx_1 \wedge dy_1 + dx_2 \wedge dy_2)$ trên $S^3$ (@ex:dfm-hopf-pullback).
- Có đúng một đạo hàm ngoài $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$ mở rộng $f \mapsto df$, tuân theo quy tắc tích với dấu $(-1)^k$, và có $d(df) = 0$ (@thm:dfm-exterior-derivative). Nó có $d \circ d = 0$ (@thm:dfm-dd-zero) và giao hoán với phép kéo lùi (@thm:dfm-pullback-d). Trên $\mathbb{R}^3$, nó là gradient, rot và độ phân kỳ (@prop:dfm-grad-curl-div), và trên các $1$-dạng nó có công thức bất biến @eq:dfm-invariant-formula.
- Đạo hàm Lie của các dạng tuân theo công thức Cartan $\mathcal{L}_X = d \, i_X + i_X \, d$ (@thm:dfm-cartan), và nó giao hoán với $d$. Các phép quay của $S^2$ bảo toàn dạng diện tích, còn dòng gradient của hàm độ cao có $\mathcal{L}_Y \omega = -2z \, \omega$. Trên $\mathbb{R}^n$, $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$ (@prop:dfm-divergence-free).
- Một dạng là đóng nếu $d\omega = 0$ và là khớp nếu $\omega = d\eta$ (@def:dfm-closed, @def:dfm-exact). Các dạng khớp là đóng. Mọi $1$-dạng trên $S^1$ đều có dạng $c \, d\theta + df$, và $d\theta$ không khớp (@prop:dfm-angle-form). Dạng diện tích của $S^2$ là đóng, và ánh xạ Hopf làm nó trở thành khớp trên $S^3$ (@prop:dfm-area-form-closed). Trên một tập mở hình sao của $\mathbb{R}^n$, mỗi dạng đóng là khớp.
- Điện trường và từ trường tạo thành một $2$-dạng $F$ trên $\mathbb{R}^4$. Các phương trình Maxwell là $dF = 0$ (@prop:dfm-maxwell) và $d{\star}F = j$, và $dj = 0$ là định luật bảo toàn điện tích. Trên $\mathbb{R}^4$, $F = dA$ với một thế $A$, duy nhất sai khác phép biến đổi $A \mapsto A + df$.
- 1-dạng chính tắc $\lambda = \sum_i p_i \, dq^i$ trên $T^*M$ không cần một lựa chọn nào (@def:dfm-tautological-form). Dạng $-d\lambda = \sum_i dq^i \wedge dp_i$ là symplectic, đóng và không suy biến (@def:dfm-symplectic-form, @thm:dfm-symplectic-canonical).
- Trường vectơ Hamilton $X_H$ có $i_{X_H} \omega = dH$ (@def:dfm-hamiltonian-field). Dòng của nó bảo toàn $H$, $\omega$ và thể tích $\omega^n$ (@thm:dfm-hamiltonian-flow). Con lắc trên $T^*S^1$ và các phép quay của $S^2$ là các ví dụ.
- Trên máy tính, các dạng có hệ số đa thức là các ánh xạ từ các tập chỉ số tới các đa thức, với tích ngoài và phép kéo lùi (@alg:dfm-exterior-algebra), và với $d$, $i_X$ và $\mathcal{L}_X$ (@alg:dfm-d).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Lambda^k(V^*)$ | không gian vectơ các $k$-tensor thay phiên trên một không gian vectơ $V$ | @sec:dfm-alternating |
| $\alpha \wedge \beta$ | tích ngoài của hai tensor thay phiên hoặc hai dạng | @sec:dfm-alternating |
| $i_v$ | phép nhân trong với một vectơ tiếp xúc $v$ hoặc một trường vectơ | @sec:dfm-alternating |
| $\Lambda^kT^*M$ | phân thớ các $k$-tensor thay phiên trên các không gian tiếp xúc của $M$ | @sec:dfm-forms |
| $\Omega^k(M)$ | không gian vectơ các $k$-dạng trơn trên một đa tạp $M$ | @sec:dfm-forms |
| $F^*\omega$ | kéo lùi của một dạng $\omega$ bởi một ánh xạ trơn $F$ | @sec:dfm-pullback |
| $d\omega$ | đạo hàm ngoài của một dạng $\omega$ | @sec:dfm-exterior-derivative |
| $\mathcal{L}_X$ | đạo hàm Lie dọc theo một trường vectơ $X$ | @sec:dfm-cartan |
| $\star F$ | toán tử sao Hodge của mêtric Minkowski, áp dụng cho một $2$-dạng $F$ trên $\mathbb{R}^4$ | @sec:dfm-maxwell |
| $\lambda$ | 1-dạng chính tắc trên một phân thớ đối tiếp xúc | @sec:dfm-symplectic |
| $X_H$ | trường vectơ Hamilton của một hàm $H$ | @sec:dfm-symplectic |
