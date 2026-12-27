---
title: "Các ánh xạ giữ nguyên bề rộng"
source: content/G16-symplectic-geometry/01-linear-algebra/09-slin-rigidity.md
source_hash: "302d8786"
translator: agent
reviewed_by: ""
---

Các ánh xạ tuyến tính symplectic không nén hình cầu. Mục này chứng minh một mệnh đề đảo: một đẳng cấu tuyến tính không bao giờ nén, theo cả hai chiều, giữ nguyên $\omega_0$ sai khác dấu. Điều kiện này chỉ nói về hình cầu, hình trụ và quan hệ bao hàm. Chương 11 dùng nó cho các giới hạn đều của các ánh xạ symplectic.

## Định lý

Một hình cầu tuyến tính bán kính $r$ là một tập $A(B^{2n}(r))$ với $A \in \operatorname{Sp}(2n)$, và một hình trụ tuyến tính bán kính $R$ là một tập $A(Z(R))$ với $A \in \operatorname{Sp}(2n)$. Ta nói rằng một ánh xạ tuyến tính $P$ nén nếu nó đưa một hình cầu tuyến tính nào đó bán kính $r$ vào trong một hình trụ tuyến tính nào đó bán kính $R < r$. Theo @thm:slin-nonsqueezing, một ánh xạ với $P^*\omega_0 = \pm\omega_0$ không nén, và ánh xạ ngược của nó cũng không nén.

::: theorem thm:slin-rigidity (Tính cứng tuyến tính) {lean="none: planned for the Lean file of this chapter"}
Cho $n \ge 1$, và cho $P$ là một đẳng cấu tuyến tính của $\mathbb{R}^{2n}$ sao cho cả $P$ lẫn $P^{-1}$ đều không nén. Khi đó $P^*\omega_0 = \omega_0$ hoặc $P^*\omega_0 = -\omega_0$.
:::

Cả hai điều kiện đều cần. Ánh xạ $P = 2 \cdot I$ không nén, nhưng $P^*\omega_0 = 4\omega_0$. Ánh xạ ngược của nó nén mỗi hình cầu.

::: lemma lem:slin-sign (Cùng một dấu cho mọi cặp) {lean="none: planned for the Lean file of this chapter"}
Cho $T$ là một ánh xạ tuyến tính của $\mathbb{R}^{2n}$ với $|\omega_0(Tu, Tv)| = |\omega_0(u, v)|$ với mọi $u$ và $v$. Khi đó $T^*\omega_0 = \omega_0$ hoặc $T^*\omega_0 = -\omega_0$.
:::

::: proof
Các hàm $f(u, v) = \omega_0(Tu, Tv)$ và $g(u, v) = \omega_0(u, v)$ là các đa thức theo $4n$ tọa độ của $u$ và $v$, và $(f - g)(f + g) = f^2 - g^2 = 0$ ở mọi nơi. Nếu $f - g$ khác $0$ tại một điểm nào đó, thì nó khác $0$ trên một lân cận của điểm này. Ở đó $f + g = 0$, và một đa thức bằng không trên một tập mở thì bằng không ở mọi nơi. Vậy $f = g$ hoặc $f = -g$.
:::

Kế hoạch như sau: nếu định lý sai, một ma trận chuyển vị hạ $\omega_0(u, v)$ từ $1$ xuống $\pm\lambda^2$ với $0 < \lambda < 1$ cho một cặp nào đó. Ta bắt đầu một cơ sở symplectic bằng $u, v$ và một cơ sở thứ hai bằng các ảnh của chúng, chia cho $\lambda$. Trong các tọa độ cho bởi các tích trong với những vectơ này, ánh xạ đặt hình cầu đơn vị vào trong $Z(\lambda)$ (@fig:slin-rigidity).

::: proof (Chứng minh của @thm:slin-rigidity)
Cho $T = P^{\mathsf T}$. Nếu $T^*\omega_0 = \varepsilon\omega_0$ với $\varepsilon = \pm1$, thì $PJ_0P^{\mathsf T} = \varepsilon J_0$. Nghịch đảo của hai vế cho $J_0 = \varepsilon P^{\mathsf T}J_0P$, và do đó $P^*\omega_0 = \varepsilon\omega_0$. Vậy theo @lem:slin-sign, chỉ cần chỉ ra rằng $|\omega_0(Tu, Tv)| = |\omega_0(u, v)|$ với mọi $u, v$. Giả sử điều này sai với một cặp $u, v$.

*Bước 1.* Nếu $|\omega_0(Tu, Tv)| > |\omega_0(u, v)|$, ta thay $P$ bằng $P^{-1}$ và thay cặp này bằng $Tu, Tv$. Ma trận chuyển vị $T^{-1}$ của $P^{-1}$ đưa cặp mới về $u, v$, và giả thiết là như nhau với $P$ và $P^{-1}$. Vậy ta có thể giả sử $|\omega_0(Tu, Tv)| < |\omega_0(u, v)|$.

*Bước 2.* Bất đẳng thức ngặt vẫn đúng nếu ta thay đổi $u$ và $v$ một chút. Ánh xạ $T$ là một đẳng cấu, nên $\omega_0(Tu, Tv)$ là một đa thức theo $u$ và $v$ không đồng nhất bằng không, và do đó nó không đồng nhất bằng không trên bất kỳ tập mở nào. Sau một thay đổi nhỏ của cặp này, $0 < |\omega_0(Tu, Tv)| < |\omega_0(u, v)|$. Chia $u$ cho $\omega_0(u, v)$. Bây giờ
$$ \omega_0(u, v) = 1 , \qquad \omega_0(Tu, Tv) = \varepsilon\lambda^2 , \qquad 0 < \lambda < 1 , \quad \varepsilon = \pm1 . $$ {#eq:slin-rigidity-values}

*Bước 3.* Cho $e_1$ và $f_1$ là các vectơ của các tọa độ $q_1$ và $p_1$. Theo @thm:slin-adapted-basis, cặp $u, v$ mở rộng được thành một cơ sở symplectic của $\mathbb{R}^{2n}$, nên có một $A \in \operatorname{Sp}(2n)$ với $Ae_1 = u$ và $Af_1 = v$. Các vectơ $Tu/\lambda$ và $\varepsilon Tv/\lambda$ cũng có giá trị $1$ qua $\omega_0$. Vậy có một $A' \in \operatorname{Sp}(2n)$ với $A'e_1 = Tu/\lambda$ và $A'f_1 = \varepsilon Tv/\lambda$. Đặt $N = A^{\mathsf T}P(A'^{\mathsf T})^{-1}$. Khi đó $N^{\mathsf T} = A'^{-1}TA$ thỏa mãn
$$ N^{\mathsf T}e_1 = \lambda e_1 , \qquad N^{\mathsf T}f_1 = \varepsilon\lambda f_1 . $$ {#eq:slin-rigidity-rows}
Tọa độ $q_1$ của $Nz$ là $\langle Nz, e_1 \rangle = \langle z, N^{\mathsf T}e_1 \rangle = \lambda q_1(z)$, và cũng như vậy tọa độ $p_1$ của $Nz$ là $\varepsilon\lambda p_1(z)$. Với $|z| < 1$, tổng các bình phương của chúng nhỏ hơn $\lambda^2$. Vậy $N$ ánh xạ $B^{2n}(1)$ vào trong $Z(\lambda)$, và
$$ P\bigl( (A'^{\mathsf T})^{-1}B^{2n}(1) \bigr) = (A^{\mathsf T})^{-1}N(B^{2n}(1)) \subseteq (A^{\mathsf T})^{-1}Z(\lambda) . $$
Các ma trận $(A'^{\mathsf T})^{-1}$ và $(A^{\mathsf T})^{-1}$ là symplectic. Vậy $P$ nén, trái với giả thiết.
:::

::: figure fig:slin-rigidity {fig=g16-slin-rigidity width=1.0}
Chứng minh của @thm:slin-rigidity với $n = 1$. (a) Các vectơ $u$ và $v$ sinh ra một hình bình hành có diện tích $1$. (b) Các ảnh $Tu$ và $Tv$ sinh ra hình bình hành nhỏ có diện tích $\lambda^2$. Các vectơ $Tu/\lambda$ và $Tv/\lambda$ sinh ra hình bình hành lớn có diện tích $1$. (c) Trong các tọa độ $\langle x, Tu/\lambda \rangle, \langle x, Tv/\lambda \rangle$ của $x$ và $\langle Px, u \rangle, \langle Px, v \rangle$ của $Px$, ánh xạ $P$ biến đĩa đơn vị thành đĩa bán kính $\lambda$.
:::

Với $n = 1$, định lý nói rằng $\det P = \pm1$. Với $n \ge 2$, thể tích không cho kết quả này, như $\operatorname{diag}(\frac13, \frac13, 3, 3)$ theo thứ tự $(q_1, p_1, q_2, p_2)$ cho thấy. Ở đây $\lambda = \frac13$ với cặp gồm các vectơ của $q_1$ và $p_1$.

## Các ánh xạ giữ nguyên bề rộng của các ellipsoid

::: corollary cor:slin-width-rigidity (Bề rộng và dạng) {lean="none: rests on the theorem of Williamson"}
Cho $P$ là một đẳng cấu tuyến tính của $\mathbb{R}^{2n}$. Khi đó $w_L(P(E)) = w_L(E)$ với mỗi ellipsoid $E$ có tâm $0$ khi và chỉ khi $P^*\omega_0 = \omega_0$ hoặc $P^*\omega_0 = -\omega_0$.
:::

::: proof
Cho $P$ giữ nguyên bề rộng của các ellipsoid có tâm $0$. Với một $E$ như vậy, tập $P^{-1}(E)$ cũng là một ellipsoid, và $w_L(P^{-1}(E)) = w_L(P(P^{-1}(E))) = w_L(E)$. Vậy $P^{-1}$ có cùng tính chất này. Giả sử $P$ hoặc $P^{-1}$, gọi nó là $K$, ánh xạ một hình cầu tuyến tính $E$ bán kính $r$ vào trong một hình trụ tuyến tính bán kính $R$. Một hình cầu tuyến tính là một ellipsoid có tâm $0$ và bề rộng $\pi r^2$. Bề rộng của hình trụ là $\pi R^2$ theo @eq:slin-width-ball. Vậy $\pi r^2 = w_L(E) = w_L(K(E)) \le \pi R^2$, và $K$ không nén. Theo @thm:slin-rigidity, $P^*\omega_0 = \pm\omega_0$.

Ngược lại, một ánh xạ trong $\operatorname{Sp}(2n)$ giữ nguyên bề rộng. Cho $P^*\omega_0 = -\omega_0$, và cho $C(q, p) = (q, -p)$. Khi đó $PC$ thuộc $\operatorname{Sp}(2n)$. Ánh xạ $C$ giữ nguyên bề rộng: nếu $z \mapsto Az + b$ là symplectic affine và đưa $B^{2n}(r)$ vào trong $E$, thì $z \mapsto CACz + Cb$ là symplectic affine và đưa $B^{2n}(r) = C(B^{2n}(r))$ vào trong $C(E)$. Vì $C^2 = 1$, các bề rộng của $E$ và $C(E)$ bằng nhau. Vậy $P = (PC)C$ giữ nguyên bề rộng.
:::

Điều kiện của hệ quả này có thể chuyển qua một giới hạn đều của các ánh xạ. Điều kiện $P^*\omega_0 = \pm\omega_0$ cho các đạo hàm thì không thể làm vậy ngay, vì các đạo hàm không nhất thiết hội tụ.

::: check chk:slin-rigidity
1. $P = \operatorname{diag}(2, 1, 1, 1)$ trên $\mathbb{R}^4$ có nén không, hay $P^{-1}$ nén? Dùng thứ tự $(q_1, p_1, q_2, p_2)$.
2. Những ánh xạ nào thỏa mãn $P^*\omega_0 = -\omega_0$ với $n = 1$? Định thức của chúng với $n = 2$ là bao nhiêu?
3. Chứng minh dùng sự kiện $T$ là một đẳng cấu ở chỗ nào?
:::
