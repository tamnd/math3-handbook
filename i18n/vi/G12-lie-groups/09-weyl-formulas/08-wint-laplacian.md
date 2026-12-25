---
title: "Toán tử Laplace và đa tạp cờ"
source: content/G12-lie-groups/09-weyl-formulas/08-wint-laplacian.md
source_hash: "6cbc4a18"
translator: agent
reviewed_by: ""
---

Các hệ số ma trận của $V(\lambda)$ là các hàm riêng của một toán tử vi phân trên $G$, và một số trong chúng tạo thành một bản sao của $V(\lambda)$.

## Toán tử Casimir

Chọn một tích vô hướng trên $\mathfrak{g}$ mà $\operatorname{Ad}(G)$ giữ nguyên, và một cơ sở trực chuẩn $X_1, \dots, X_d$. Các phép tịnh tiến của tích vô hướng này cho một mêtric Riemann trên $G$ bất biến từ cả hai phía. Một vectơ $X \in \mathfrak{g}$ tác động lên các hàm trơn như một trường vectơ bất biến trái, $(Xf)(g) = \frac{d}{ds}f(g\exp sX)$ tại $s = 0$. Toán tử Casimir là
$$ \Omega f = \sum_{k=1}^d X_k(X_kf) . $$ {#eq:wint-omega}
Nó không phụ thuộc vào cơ sở, vì ma trận từ một cơ sở trực chuẩn đến một cơ sở trực chuẩn khác là trực giao. Nó là [[laplace-beltrami|toán tử Laplace-Beltrami]] của mêtric: dòng của $X_k$ gồm các phép tịnh tiến phải, và chúng giữ nguyên độ đo Haar, nên $\operatorname{div} X_k = 0$, và chứng minh của @prop:sutw-casimir áp dụng được. Với @eq:mtor-form, tích vô hướng cho các tích vô hướng trên $i\mathfrak{t}$ và trên $i\mathfrak{t}^*$. Trong mục này, ta viết $|\mu|^2 = (\mu, \mu)$.

::: proposition prop:wint-laplacian (Các trị riêng của toán tử Laplace) {lean="none: phát biểu dùng toán tử Laplace của một nhóm Lie compact, mà Mathlib không có"}
Mỗi hệ số ma trận $\varphi$ của $V(\lambda)$ thỏa mãn
$$ -\Omega\varphi = c_\lambda\varphi , \qquad c_\lambda = |\lambda + \rho|^2 - |\rho|^2 = |\lambda|^2 + 2(\lambda, \rho) . $$ {#eq:wint-casimir}
Hơn nữa, $c_\lambda > 0$ với $\lambda \ne 0$.
:::

::: proof
Với $\varphi(g) = \langle v, gw \rangle$, ta có $X\varphi(g) = \langle v, gXw \rangle$. Vậy $\Omega\varphi$ là hệ số của $v$ và $Cw$ với $C = \sum_k X_k^2$ trên $V(\lambda)$. Với $g \in G$, các phần tử $\operatorname{Ad}(g)X_k$ cũng là một cơ sở trực chuẩn, nên $gCg^{-1} = C$. Theo bổ đề Schur, $C$ là một số. Ta tính nó trên một vectơ $v_\lambda \ne 0$ có trọng $\lambda$.

*Xuyến.* Cho $H_1, \dots, H_r$ là một cơ sở trực chuẩn của $i\mathfrak{t}$. Các $iH_j$ là một cơ sở trực chuẩn của $\mathfrak{t}$, và $\sum_j (iH_j)^2v_\lambda = -\sum_j \lambda(H_j)^2v_\lambda = -|\lambda|^2v_\lambda$.

*Các nghiệm.* Phần bù trực giao của $\mathfrak{t}$ là tổng trực giao của các mặt phẳng $\mathfrak{g} \cap (\mathfrak{g}_\alpha \oplus \mathfrak{g}_{-\alpha})$ với $\alpha \in \Phi^+$. Lấy $E = Y + iZ$ và $F = -\sigma E = -Y + iZ$ như trong @thm:mtor-su2-root. Với mở rộng song tuyến tính $B$ của tích vô hướng, $B(E, E) = 0$, vì $\operatorname{Ad}(T)$ giữ nguyên $B$ và $2\alpha \ne 0$. Vậy $Y \perp Z$ và $|Y| = |Z|$. Chứng minh của định lý đó cho $|Y|^2 + |Z|^2 = 2/(\alpha, \alpha)$. Do đó $\sqrt{(\alpha, \alpha)}\,Y$ và $\sqrt{(\alpha, \alpha)}\,Z$ là một cơ sở trực chuẩn của mặt phẳng. Với $Y = \frac12(E - F)$ và $Z = \frac1{2i}(E + F)$, ta được $Y^2 + Z^2 = -\frac12(EF + FE)$. Bây giờ $Ev_\lambda = 0$, vì $\lambda + \alpha$ không là một trọng. Vậy $EFv_\lambda = [E, F]v_\lambda = \lambda(\alpha^\vee)v_\lambda$, và mặt phẳng này đóng góp
$$ (\alpha, \alpha)(Y^2 + Z^2)v_\lambda = -\tfrac12(\alpha, \alpha)\lambda(\alpha^\vee)v_\lambda = -(\lambda, \alpha)v_\lambda . $$
Tổng trên mọi mặt phẳng là $-2(\lambda, \rho)v_\lambda$. Điều này cho $c_\lambda$. Vì $\lambda$ trội, $(\lambda, \rho) \ge 0$. Vậy $c_\lambda \ge |\lambda|^2$.
:::

Theo @thm:pewe-peter-weyl, các hệ số sinh ra một không gian con trù mật của $L^2(G)$. Vậy các số $c_\lambda$ là tất cả các trị riêng của $-\Omega$, và $V(\lambda)$ đóng góp $d_{V(\lambda)}^2$ vào bội của $c_\lambda$.

::: example ex:wint-casimir ($SU(2)$ và $SU(3)$)
Lấy $\langle X, Y \rangle = -2\operatorname{tr}(XY)$. Khi đó $(\alpha, \alpha) = 1$ với mỗi nghiệm. Với $SU(2)$ và $\lambda = m\frac\alpha2$, ta được $c_\lambda = \frac14(m + 1)^2 - \frac14 = \frac14m(m + 2)$, như trong @prop:sutw-casimir. Với $SU(3)$ và $\lambda = a\omega_1 + b\omega_2$
$$ c_\lambda = \tfrac13(a^2 + ab + b^2) + a + b . $$ {#eq:wint-casimir-su3}
Với các biểu diễn có số chiều $3$, $8$, $6$, $10$ và $27$, số $c_\lambda$ lần lượt là $\frac43$, $3$, $\frac{10}3$, $6$ và $8$. Trị riêng nhỏ nhất khác $0$ là $\frac43$, với bội $9 + 9 = 18$ từ $V(1, 0)$ và $V(0, 1)$.
:::

## Biểu diễn như một không gian hàm

Với $\lambda \in X^*(T)$, cho $\Gamma(\lambda)$ là không gian các hàm trơn $f \colon G \to \mathbb{C}$ với
$$ f(gt) = e^{-\lambda}(t)f(g) \;\; (t \in T) , \qquad Zf = 0 \;\; (Z \in \mathfrak{g}_{-\alpha}, \; \alpha \in \Phi^+) . $$ {#eq:wint-sections}
Ở đây $(X + iY)f = Xf + i(Yf)$. Nhóm tác động bởi $(af)(g) = f(a^{-1}g)$.

::: theorem thm:wint-borel-weil (Định lý Borel và Weil) {lean="none: phát biểu dùng các lát cắt chỉnh hình của các phân thớ đường thẳng trên đa tạp cờ, mà Mathlib không có"}
Nếu $\lambda$ trội thì $\Gamma(\lambda) \cong V(\lambda)$. Nếu $\lambda$ không trội thì $\Gamma(\lambda) = 0$.
:::

::: proof
Cho $V = V(\mu)$. Theo @thm:pewe-frobenius, mỗi $G$-ánh xạ từ $V$ đến các hàm thỏa mãn điều kiện thứ nhất có dạng $u \mapsto f_u$, $f_u(g) = \langle w, g^{-1}u \rangle$, với $w \in V$. Điều kiện trên $T$ nói rằng $tw = e^\lambda(t)w$. Với $X \in \mathfrak{g}$, ta được $Xf_u(g) = \langle w, -Xg^{-1}u \rangle = \langle Xw, g^{-1}u \rangle$. Vậy $Zf_u(g) = \langle (\sigma Z)w, g^{-1}u \rangle$, vì tích vô hướng phản tuyến tính theo biến thứ nhất. Các $g^{-1}u$ sinh ra $V$, và $\sigma\mathfrak{g}_{-\alpha} = \mathfrak{g}_\alpha$. Do đó mọi $f_u$ nằm trong $\Gamma(\lambda)$ khi và chỉ khi $w$ có trọng $\lambda$ và $\mathfrak{g}_\alpha w = 0$ với mọi $\alpha \in \Phi^+$.

Cho $w \ne 0$ là một vectơ như vậy. Trong chứng minh của @prop:wint-laplacian, ta có thể lấy $w$ thay cho $v_\lambda$, nên $C$ tác động lên $w$ bởi $-(|\lambda + \rho|^2 - |\rho|^2)$. Nhưng $C$ là số $-(|\mu + \rho|^2 - |\rho|^2)$. Vậy $|\lambda + \rho| = |\mu + \rho|$. Vectơ $w$ bị $E$ triệt tiêu, nên trong biểu diễn của $SU(2)$ ứng với $\alpha$, nó có một trọng $\lambda(\alpha^\vee) \ge 0$. Vậy $\lambda$ trội. Cho $\kappa = \mu - \lambda$. Khi đó $\kappa \ge 0$, và $|\mu + \rho|^2 = |\lambda + \rho|^2 + 2(\lambda + \rho, \kappa) + |\kappa|^2$. Hai số hạng cuối $\ge 0$, nên $\kappa = 0$. Do đó $\Gamma(\lambda)$ chứa $V(\lambda)$ một lần nếu $\lambda$ trội, và không chứa $V(\mu)$ nào khác.

Còn phải chứng minh rằng $\Gamma(\lambda)$ không có phần tử nào khác. Cho $f \in \Gamma(\lambda)$. Với $V = V(\mu)$, hàm $f_V = d_V\int_G \overline{\chi_V(a)}\,(af) \, da$ cũng nằm trong $\Gamma(\lambda)$, vì cả hai điều kiện đều tuyến tính và giao hoán với tác động. Nó là phần của $f$ trong $\mathcal{M}(\overline V)$, một tổng các bản sao của $V$ dưới tác động của $G$ (@thm:pewe-plancherel). Vậy $f_V = 0$ với $\mu \ne \lambda$, và $f$ nằm trong bản sao của $V(\lambda)$, hoặc bằng $0$.
:::

::: example ex:wint-borel-weil (Đa thức)
Cho $G = SU(2)$ và $\lambda = m\frac\alpha2$, nên $e^\lambda(d(t)) = e^{imt}$. Cột thứ nhất của $g$ được xác định bởi cột thứ hai $z \in S^3$, nên một hàm trên $G$ là một hàm $h(z)$ trên $S^3$. Điều kiện thứ nhất là $h(e^{-it}z) = e^{-imt}h(z)$. Không gian $\mathfrak{g}_{-\alpha}$ được sinh bởi $F$. Một đa thức $h$ theo $z_1, z_2$, không có $\bar z_1, \bar z_2$, là một hàm chỉnh hình của ma trận $g$, cả trên $SL(2, \mathbb{C})$. Vậy $Ff(g)$ là đạo hàm của $h$ dọc theo $g\exp(sF)$ tại $s = 0$. Ma trận này có cùng cột thứ hai với $g$, nên $Ff = 0$. Các đa thức thuần nhất bậc $m$ thỏa mãn cả hai điều kiện, và chúng có số chiều $m + 1$. Theo định lý, chúng là cả $\Gamma(\lambda)$. Tác động $h(a^{-1}z)$ là tác động của @eq:sutw-action. Vậy $\Gamma(\lambda)$ là không gian $V_m$ của Chương 6. Với $m < 0$, không có đa thức nào như vậy, và $\Gamma(\lambda) = 0$.
:::

Điều kiện thứ nhất nói rằng $f$ là một lát cắt của một phân thớ đường thẳng trên $G/T$, như trong Mục 7.8. Đa tạp $G/T$ được gọi là đa tạp cờ, vì với $U(n)$, các điểm của nó là các xích không gian con $L_1 \subset \dots \subset L_n = \mathbb{C}^n$ với $\dim L_k = k$. Ta phát biểu mà không chứng minh dạng thông thường của định lý (Knapp [@knapp2023], Bröcker và tom Dieck [@broeckertomdieck1985]). Đa tạp $G/T$ và phân thớ đường thẳng có các cấu trúc phức, và điều kiện thứ hai nói rằng lát cắt là chỉnh hình. Vậy $V(\lambda)$ là không gian các lát cắt chỉnh hình.

::: check chk:wint-laplacian
1. Tìm $c_\lambda$ cho $SO(3)$ và tích vô hướng $-\frac12\operatorname{tr}(XY)$ của các ma trận $3 \times 3$, mà với nó $(\alpha, \alpha) = 1$. Cũng tìm bội của mỗi trị riêng trên $L^2(SO(3))$.
2. $\Gamma(0)$ là gì?
3. Điều gì thay đổi trong @prop:wint-laplacian nếu tích vô hướng trên $\mathfrak{g}$ được nhân với $s > 0$?
:::
