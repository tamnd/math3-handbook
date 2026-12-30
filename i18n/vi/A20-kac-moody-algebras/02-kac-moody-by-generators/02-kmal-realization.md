---
title: "Chỗ cho các nghiệm"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/02-kmal-realization.md
source_hash: "ce1d5a91"
translator: agent
reviewed_by: ""
---

Các nghiệm phải nằm trong một không gian mà ở đó chúng vẫn độc lập tuyến tính. Khi $\det A = 0$, bao tuyến tính của các $h_i$ quá nhỏ, và ta thêm vào đó vài phần tử.

Trong $\mathfrak{sl}_3$, các phần tử $h_1, h_2$ sinh ra không gian các ma trận chéo có vết $0$, và các nghiệm đơn $\alpha_1, \alpha_2$ là các dạng tuyến tính trên không gian này sao cho $\alpha_j(h_i) = a_{ij}$. Các giá trị của $\alpha_j$ trên các $h_i$ tạo thành cột $j$ của $A$. Với $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$, hai cột phụ thuộc tuyến tính, nên trên bao tuyến tính của $h_1, h_2$ ta được $\alpha_1 = -\alpha_2$. Khi đó $e_1$ và $f_2$ có cùng một trọng, và các trọng không còn phân biệt được các bậc. Cách chữa là một không gian lớn hơn.

::: definition def:kmal-realization (Thể hiện của ma trận) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet; Mathlib's CartanMatrix.Realisation is for finite type only"}
Cho $A = (a_{ij})$ là một ma trận phức cỡ $n \times n$ có hạng $\ell$. Một **thể hiện của ma trận** $A$ (realization) là một bộ ba $(\mathfrak{h}, \Pi, \Pi^\vee)$ gồm một không gian vectơ phức $\mathfrak{h}$ và hai họ
$$ \Pi = \{\alpha_1, \dots, \alpha_n\} \subset \mathfrak{h}^*, \qquad \Pi^\vee = \{\alpha_1^\vee, \dots, \alpha_n^\vee\} \subset \mathfrak{h} $$
sao cho

1. $\Pi$ độc lập tuyến tính, và $\Pi^\vee$ độc lập tuyến tính;
2. $\langle \alpha_i^\vee, \alpha_j \rangle = a_{ij}$ với mọi $i, j$;
3. $\dim \mathfrak{h} = 2n - \ell$.

Các $\alpha_i$ là các nghiệm đơn và các $\alpha_i^\vee$ là các đối nghiệm đơn. Một đẳng cấu tới một thể hiện thứ hai $(\mathfrak{h}_1, \Pi_1, \Pi_1^\vee)$ là một song ánh tuyến tính $\phi\colon \mathfrak{h} \to \mathfrak{h}_1$ sao cho $\phi(\alpha_i^\vee) = \beta_i^\vee$ và $\langle \phi(h), \beta_i \rangle = \langle h, \alpha_i \rangle$ với mọi $h$ và mọi $i$, ở đây $\Pi_1 = \{\beta_i\}$ và $\Pi_1^\vee = \{\beta_i^\vee\}$.
:::

Ta viết $\langle h, \lambda \rangle$ và $\langle \lambda, h \rangle$ cho cùng một số $\lambda(h)$. Điều kiện 2 là quy ước @eq:gcmx-entry của Chương 1. Ta cũng viết $Q = \sum_i \mathbb{Z}\alpha_i$ cho dàn nghiệm và $Q_+ = \sum_i \mathbb{Z}_{\ge 0}\alpha_i$.

::: pitfall pit:kmal-dimension
Điều kiện 3 là một phần của định nghĩa. Nếu bỏ nó, bạn có thể lấy $A = (2)$, $\mathfrak{h} = \mathbb{C}^2$, $\alpha^\vee = (1, 0)$ và $\alpha$ là dạng $(x, y) \mapsto 2x$. Các điều kiện 1 và 2 đúng, nhưng $\alpha$ triệt tiêu phần tử $(0, 1)$, và phần tử này trở thành một phần tử tâm của đại số ở @sec:kmal-algebra. Đại số ấy là $\mathfrak{sl}_2 \oplus \mathbb{C}$, không phải $\mathfrak{sl}_2$. Tâm của nó có chiều $1$, không phải $n - \operatorname{rank} A = 0$ như trong @prop:kmal-centre.
:::

::: proposition prop:kmal-realization (Thể hiện tồn tại và duy nhất) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận phức cỡ $n \times n$ có hạng $\ell$.

1. Nếu một không gian $\mathfrak{h}$ chứa $n$ vectơ độc lập tuyến tính $\alpha_i^\vee$ và không gian đối ngẫu của nó chứa $n$ dạng độc lập tuyến tính $\alpha_j$ sao cho $\langle \alpha_i^\vee, \alpha_j \rangle = a_{ij}$, thì $\dim \mathfrak{h} \ge 2n - \ell$.
2. Tồn tại một thể hiện của $A$.
3. Hai thể hiện của $A$ thì đẳng cấu. Đẳng cấu ấy duy nhất khi và chỉ khi $\det A \neq 0$.
:::

::: proof
Kế hoạch: đếm chiều bằng ánh xạ $\psi(h) = (\langle h, \alpha_j \rangle)_j$; dựng một thể hiện từ ma trận $(A \mid E)$; và cố định một cơ sở của $\mathfrak{h}$ qua các giá trị của nó dưới $\psi$.

*Phần 1.* Đặt $m = \dim \mathfrak{h}$ và $\psi\colon \mathfrak{h} \to \mathbb{C}^n$, $\psi(h) = (\langle h, \alpha_1 \rangle, \dots, \langle h, \alpha_n \rangle)$. Các dạng $\alpha_j$ độc lập tuyến tính, nên $\psi$ là toàn ánh, và hạt nhân $K$ của nó có chiều $m - n$. Gọi $U$ là bao tuyến tính của các $\alpha_i^\vee$, vậy $\dim U = n$. Ta có $\psi(\alpha_i^\vee)$ là hàng $i$ của $A$, nên $\psi(U)$ là không gian hàng của $A$, có chiều $\ell$. Do đó $\dim(U \cap K) = n - \ell$, và $m - n = \dim K \ge n - \ell$.

*Phần 2.* Không gian cột của $A$ có chiều $\ell$. Chọn một ma trận $E$ cỡ $n \times (n - \ell)$ sao cho các cột của $E$ bổ sung không gian cột ấy thành một cơ sở của $\mathbb{C}^n$. Khi đó ma trận $B = (A \mid E)$ cỡ $n \times (2n - \ell)$ có hạng $n$. Gọi $\mathfrak{h}$ là không gian các hàng có độ dài $2n - \ell$, và đồng nhất $\mathfrak{h}^*$ với các cột, ghép cặp bằng tích ma trận. Gọi $\alpha_i^\vee$ là hàng $i$ của $B$, và gọi $\alpha_j$ là cột có $1$ tại vị trí $j$ và $0$ ở mọi chỗ khác, với $j \le n$. Các hàng của $B$ độc lập tuyến tính vì $B$ có hạng $n$, các $\alpha_j$ độc lập tuyến tính, và $\langle \alpha_i^\vee, \alpha_j \rangle = b_{ij} = a_{ij}$.

*Phần 3.* Cho $(\mathfrak{h}, \Pi, \Pi^\vee)$ là một thể hiện, với $\psi$, $U$ và $K$ như ở phần 1. Ta có $\dim K = n - \ell = \dim(U \cap K)$, nên $K \subseteq U$. Cố định các vectơ $r_1, \dots, r_{n - \ell}$ trong $\mathbb{C}^n$ bổ sung không gian hàng của $A$ thành $\mathbb{C}^n$, và chọn $d_k \in \mathfrak{h}$ sao cho $\psi(d_k) = r_k$. Ta khẳng định rằng các $\alpha_i^\vee$ và các $d_k$ tạo thành một cơ sở của $\mathfrak{h}$. Số các vectơ ấy là $2n - \ell$. Lấy $h \in \mathfrak{h}$. Các ảnh $\psi(\alpha_i^\vee)$ và $\psi(d_k)$ sinh ra $\mathbb{C}^n$, nên có một tổ hợp $x$ của các vectơ trên sao cho $\psi(x) = \psi(h)$. Khi đó $h - x \in K \subseteq U$, và $h$ nằm trong bao tuyến tính của chúng.

Làm như vậy trong một thể hiện thứ hai $(\mathfrak{h}_1, \{\beta_i\}, \{\beta_i^\vee\})$ với cùng các vectơ $r_k$, và được các $d_k'$. Định nghĩa $\phi$ trên các cơ sở bởi $\phi(\alpha_i^\vee) = \beta_i^\vee$ và $\phi(d_k) = d_k'$. Khi đó $\langle \phi(h), \beta_j \rangle = \langle h, \alpha_j \rangle$ đúng với mỗi vectơ cơ sở: hai vế đều bằng $a_{ij}$ khi $h = \alpha_i^\vee$, và đều bằng phần tử thứ $j$ của $r_k$ khi $h = d_k$. Vậy $\phi$ là một đẳng cấu.

Nếu $\det A \neq 0$ thì $\ell = n$ và $\mathfrak{h} = U$, và đẳng cấu được cố định bởi $\phi(\alpha_i^\vee) = \beta_i^\vee$. Nếu $\det A = 0$, gọi $U_1$ là bao tuyến tính của các $\beta_i^\vee$, và gọi $K_1 \subseteq \mathfrak{h}_1$ là tập các $h$ sao cho $\langle h, \beta_j \rangle = 0$ với mọi $j$. Như trên, $K_1 \subseteq U_1$, và $K_1$ chứa một phần tử $c \neq 0$. Chỉ đổi $\phi$ tại $d_1$, thành $\phi'(d_1) = d_1' + c$. Phép ghép cặp với mỗi $\beta_j$ không đổi, và các ảnh vẫn tạo thành một cơ sở vì $c \in K_1 \subseteq U_1$. Vậy $\phi' \neq \phi$ là một đẳng cấu thứ hai.
:::

Với một ma trận afin không phân tích được, hạng bằng $n - 1$ (@def:gcmx-types), nên $\dim \mathfrak{h} = n + 1$. Phần 3 của chứng minh cho thấy $\mathfrak{h}$ được sinh bởi các đối nghiệm và một phần tử nữa là $d$, chọn sao cho hàng $(\langle d, \alpha_j \rangle)_j$ không nằm trong không gian hàng của $A$.

::: example ex:kmal-realization-affine (Một thể hiện của $(2, -2; -2, 2)$ trong $\mathbb{C}^3$)
Ở đây $n = 2$, $\ell = 1$ và $\dim \mathfrak{h} = 3$. Không gian cột của $A$ là đường thẳng sinh bởi $(1, -1)$, và $E = (0, 1)^T$ bổ sung nó. Vậy $B$ có các hàng $\alpha_1^\vee = (2, -2, 0)$ và $\alpha_2^\vee = (-2, 2, 1)$, và $\alpha_1, \alpha_2$ là hai dạng tọa độ đầu tiên. Khi đó $K = \alpha_1^\vee + \alpha_2^\vee = (0, 0, 1)$ thỏa $\langle K, \alpha_1 \rangle = \langle K, \alpha_2 \rangle = 0$. Phần tử $d = (0, 1, 0)$ thỏa $\langle d, \alpha_1 \rangle = 0$ và $\langle d, \alpha_2 \rangle = 1$, và $\alpha_1^\vee, \alpha_2^\vee, d$ tạo thành một cơ sở. Trong $\mathfrak{h}^*$, nghiệm $\delta = \alpha_1 + \alpha_2$ thỏa $\langle \alpha_i^\vee, \delta \rangle = 0$ với cả hai $i$, vì các hàng của $A$ có tổng bằng $0$; nhưng $\langle d, \delta \rangle = 1$, nên $\delta \neq 0$. @fig:kmal-realization vẽ thể hiện này.
:::

::: figure fig:kmal-realization {fig=a20-kmal-realization width=0.95}
Thể hiện của @ex:kmal-realization-affine, vẽ trên $\mathbb{R}$. Bên trái, trong $\mathfrak{h}$, các đối nghiệm $\alpha_1^\vee$ và $\alpha_2^\vee$ sinh ra một mặt phẳng, phần tử $K = \alpha_1^\vee + \alpha_2^\vee$ nằm trong mặt phẳng ấy, và $d$ đi ra khỏi nó. Mũi tên chỉ $2d$, và đường đứt nét nối đầu mũi tên với hình chiếu vuông góc của nó trên mặt phẳng. Bên phải, trong $\mathfrak{h}^*$, là các nghiệm $\alpha_1$, $\alpha_2$ và $\delta = \alpha_1 + \alpha_2$, cùng đường thẳng gồm các dạng triệt tiêu trên cả hai đối nghiệm, tức là đường thẳng đi qua $\delta$.
:::

::: check chk:kmal-realization

1. Tìm chiều của $\mathfrak{h}$ với $A = 2I_n$, với một ma trận afin không phân tích được cỡ $n$, và với $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$.
2. Trong @ex:kmal-realization-affine, những phần tử $h \in \mathfrak{h}$ nào thỏa $\langle h, \alpha_1 \rangle = \langle h, \alpha_2 \rangle = 0$?
:::
