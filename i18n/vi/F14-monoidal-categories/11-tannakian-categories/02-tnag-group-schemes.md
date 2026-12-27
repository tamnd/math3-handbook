---
title: "Lược đồ nhóm afin trên một trường"
source: content/F14-monoidal-categories/11-tannakian-categories/02-tnag-group-schemes.md
source_hash: "c80ec83b"
translator: agent
reviewed_by: ""
---

Cho một phần tử khả nghịch của $R$ cũng là cho một đồng cấu $K[x, x^{-1}] \to R$, và cho một phần tử của $R$ cũng là cho một đồng cấu $K[x] \to R$. Cũng như với $\operatorname{SL}_2$, một đại số cố định cho ta nhóm ứng với mỗi $R$. Đó là tất cả những gì ta đòi hỏi.

::: definition def:tnag-group-scheme (Lược đồ nhóm afin)
Một **lược đồ nhóm afin** trên $K$ là một hàm tử $G \colon \mathsf{CAlg}_K \to \mathsf{Grp}$ sao cho có một đại số giao hoán $\mathcal{O}(G)$ và các song ánh $G(R) \cong \operatorname{Hom}(\mathcal{O}(G), R)$ tự nhiên theo $R$. Các phần tử của $G(R)$ là các *điểm* của $G$ trên $R$. Một đồng cấu $G \to G'$ là một phép biến đổi tự nhiên mà các ánh xạ $G(R) \to G'(R)$ của nó là các đồng cấu nhóm.
:::

Ta đồng nhất $g \in G(R)$ với đồng cấu $\mathcal{O}(G) \to R$ tương ứng, và ký hiệu $f(g) \in R$ là giá trị của đồng cấu ấy tại $f$. Vậy $\mathcal{O}(G)$ là *đại số các hàm* trên $G$. Đại số này là duy nhất sai khác một đẳng cấu duy nhất. Với các đồng cấu $g, h \colon A \to R$ giữa các đại số giao hoán, gọi $[g, h] \colon A \otimes A \to R$ là đồng cấu $f \otimes f' \mapsto f(g) f'(h)$.

::: theorem thm:tnag-hopf (Lược đồ nhóm afin là đại số Hopf giao hoán)
Cho $K$ là một trường bất kỳ.

1. Nếu $H$ là một đại số Hopf giao hoán thì $R \mapsto \operatorname{Hom}(H, R)$ là một lược đồ nhóm afin với phép nhân, phần tử trung hòa và phép lấy nghịch đảo
$$ gh = [g, h] \circ \Delta , \qquad 1 = \eta_R \circ \varepsilon , \qquad g^{-1} = g \circ S . $$ {#eq:tnag-group-law}
2. Nếu $G$ là một lược đồ nhóm afin thì $\mathcal{O}(G)$ có đúng một cấu trúc đại số Hopf sao cho @eq:tnag-group-law là luật nhóm của $G$.
3. Các đồng cấu $G \to G'$ tương ứng với các đồng cấu đại số Hopf $\mathcal{O}(G') \to \mathcal{O}(G)$: mỗi $\varphi$ cho ta đồng cấu $g \mapsto g \circ \varphi$. Vậy phạm trù các lược đồ nhóm afin trên $K$ tương đương với phạm trù đối của phạm trù các đại số Hopf giao hoán.
:::

::: proof
*Phần 1.* Tích $gh$ là [[convolution-of-linear-maps|tích chập]] của $g$ và $h$. Tích này là một đồng cấu đại số vì $R$ giao hoán. Theo @prop:hpfm-convolution, phép nhân này có tính kết hợp và có đơn vị $\eta_R \circ \varepsilon$. Vì $H$ giao hoán nên $S$ là một đồng cấu đại số theo @thm:hpfm-antipode, và $g \circ S$ cũng vậy. Theo phần 2 của @prop:hpfm-convolution, $g^{-1} g = g \circ (S * 1_H) = 1$ và $g g^{-1} = g \circ (1_H * S) = 1$. Với một đồng cấu $u \colon R \to R'$, mệnh đề ấy cho ta $u \circ (gh) = (u \circ g)(u \circ h)$.

*Phần 2.* Đặt $A = \mathcal{O}(G)$. Nhóm $G(A \otimes A)$ có hai phần tử $i_1(f) = f \otimes 1$ và $i_2(f) = 1 \otimes f$. Gọi $\Delta$ là tích $i_1 i_2$ của chúng. Với $g, h \in G(R)$, ta có $[g, h] \circ i_1 = g$ và $[g, h] \circ i_2 = h$. Vì $G$ là một hàm tử đến phạm trù các nhóm nên $G([g, h])$ đưa tích $i_1 i_2$ đến $gh$. Vậy $gh = [g, h] \circ \Delta$. Gọi $\varepsilon$ là phần tử trung hòa của $G(K)$. Khi đó $\eta_R \circ \varepsilon$ là phần tử trung hòa của $G(R)$. Gọi $S$ là nghịch đảo của $1_A$ trong nhóm $G(A)$. Đồng cấu $G(g) \colon G(A) \to G(R)$ đưa $1_A$ đến $g$, nên nó đưa $S$ đến $g^{-1}$. Đó là đẳng thức $g^{-1} = g \circ S$.

Trong $G(A \otimes A \otimes A)$, gọi $j_1, j_2, j_3$ là ba phép nhúng của $A$. Theo công thức cho các tích, $(j_1 j_2) j_3 = (\Delta \otimes 1) \circ \Delta$ và $j_1 (j_2 j_3) = (1 \otimes \Delta) \circ \Delta$, nên $\Delta$ có tính đối kết hợp. Trong $G(A)$, đẳng thức $1_A \cdot 1 = 1_A$ là $(1 \otimes \varepsilon) \circ \Delta = 1_A$, và $1 \cdot 1_A = 1_A$ là luật đối đơn vị còn lại. Các đẳng thức $S \cdot 1_A = 1 = 1_A \cdot S$ trong $G(A)$ là hai đẳng thức @eq:hpfm-antipode. Vậy $A$ là một đại số Hopf. Cấu trúc này là duy nhất, vì @eq:tnag-group-law buộc $\Delta = i_1 i_2$, và khi đó $\varepsilon$ và $S$ được xác định.

*Phần 3.* Theo bổ đề Yoneda (@thm:yon-lemma), các phép biến đổi tự nhiên $G \to G'$ giữa các hàm tử đến phạm trù các tập hợp là các ánh xạ $g \mapsto g \circ \varphi$ với các đồng cấu đại số $\varphi \colon \mathcal{O}(G') \to \mathcal{O}(G)$. Nếu $\varphi$ tương thích với $\Delta$ và $\varepsilon$ thì $g \mapsto g \circ \varphi$ tương thích với các tích theo @prop:hpfm-convolution. Ngược lại, giả sử ánh xạ này tương thích với các tích. Đối với tích $i_1 i_2 = \Delta$, giả thiết ấy nói rằng $\Delta \circ \varphi = (i_1 \circ \varphi)(i_2 \circ \varphi) = (\varphi \otimes \varphi) \circ \Delta'$. Phần tử trung hòa được đưa đến phần tử trung hòa, nên $\varepsilon \circ \varphi = \varepsilon'$. Theo @thm:hpfm-antipode, một $\varphi$ như vậy tương thích với các ánh xạ đối cực. Cùng với phần 1 và phần 2, ta được phép tương đương.
:::

@fig:tnag-hopf-dictionary cho thấy cả hai phía.

::: figure fig:tnag-hopf-dictionary {fig=f14-tnag-hopf-dictionary width=0.95}
Bên trái: các ánh xạ của một nhóm. Bên phải: các ánh xạ của đại số các hàm trên nhóm ấy, với mọi mũi tên đảo chiều. Công thức ở giữa nối hai phía với nhau, và hàng cuối là luật kết hợp.
:::

## Ví dụ

::: example ex:tnag-groups (Sáu lược đồ nhóm afin)
Trong mỗi trường hợp, phép đối nhân đến từ luật nhóm.

1. *Nhóm cộng tính* $\mathbb{G}_a$ có $\mathbb{G}_a(R) = R$ với phép cộng. Ở đây $\mathcal{O}(\mathbb{G}_a) = K[x]$ và $\Delta(x) = x \otimes 1 + 1 \otimes x$.
2. *Nhóm nhân tính* $\mathbb{G}_m$ có $\mathbb{G}_m(R) = R^\times$. Ở đây $\mathcal{O}(\mathbb{G}_m) = K[x, x^{-1}]$ và $\Delta(x) = x \otimes x$.
3. Với $n \geq 1$, các *căn của đơn vị* $\mu_n(R) = \{ r \in R : r^n = 1 \}$ có $\mathcal{O}(\mu_n) = K[x]/(x^n - 1)$ với $\Delta(x) = x \otimes x$.
4. Nhóm $\operatorname{GL}_n(R)$ có $\mathcal{O}(\operatorname{GL}_n) = K[x_{ij}, 1/\det]$ với $\Delta(x_{ij}) = \sum_k x_{ik} \otimes x_{kj}$. Với một không gian hữu hạn chiều $V$, $\operatorname{GL}_V(R)$ là nhóm các tự đẳng cấu của $R$-môđun $V \otimes R$.
5. Cho $K$ có đặc số $p > 0$. Khi đó $\alpha_p(R) = \{ r \in R : r^p = 0 \}$ là một nhóm với phép cộng, vì $(r + s)^p = r^p + s^p$. Ở đây $\mathcal{O}(\alpha_p) = K[x]/(x^p)$ với $\Delta(x) = x \otimes 1 + 1 \otimes x$.
6. Một nhóm hữu hạn $\Gamma$ cho ta *nhóm hằng* với $\mathcal{O} = K^\Gamma$, đại số các hàm trên $\Gamma$. Một điểm trên $R$ là một cách chọn các phần tử lũy đẳng $e_g \in R$ với $e_g e_h = 0$ khi $g \neq h$ và $\sum_g e_g = 1$. Nếu $R \neq 0$ chỉ có các phần tử lũy đẳng $0$ và $1$ thì có đúng một $e_g$ bằng $1$, và nhóm các điểm là $\Gamma$.
:::

::: example ex:tnag-mu-three (Những điểm mà bạn không thấy)
Đại số $\mathcal{O}(\mu_3) = K[x]/(x^3 - 1)$ có số chiều 3 trên mỗi trường. Nhưng $\mu_3$ có một điểm trên $\mathbb{Q}$ và ba điểm trên $\mathbb{C}$. Trong đặc số 3, ta có $x^3 - 1 = (x - 1)^3$, nên chỉ có một điểm trên mỗi trường. Nhưng trên $\mathbb{F}_3[e]$ với $e^2 = 0$ thì có ba điểm: $1$, $1 + e$ và $1 - e$.

Tương tự, $\alpha_p$ có một điểm duy nhất là $0$ trên mỗi trường, còn đại số của $\alpha_p$ có số chiều $p$. Vậy các điểm trên các trường không xác định được nhóm.
:::

Các đại số của $\mathbb{G}_m$ và $\mu_n$ là các đại số nhóm $K[\mathbb{Z}]$ và $K[\mathbb{Z}/n]$.

::: definition def:tnag-diagonalizable (Lược đồ nhóm chéo hóa được)
Cho $\Gamma$ là một nhóm abel, viết theo phép nhân. Lược đồ nhóm afin $D(\Gamma)$ với $\mathcal{O}(D(\Gamma)) = K[\Gamma]$ và $\Delta(\gamma) = \gamma \otimes \gamma$ có các điểm $D(\Gamma)(R) = \operatorname{Hom}(\Gamma, R^\times)$. Một lược đồ nhóm afin đẳng cấu với một $D(\Gamma)$ nào đó là một **lược đồ nhóm chéo hóa được**.
:::

Vậy $\mathbb{G}_m = D(\mathbb{Z})$ và $\mu_n = D(\mathbb{Z}/n)$. Nhóm $\mathbb{G}_a$ không chéo hóa được: các phần tử kiểu nhóm sinh ra không gian $K[\Gamma]$, còn trong $K[x]$ phần tử kiểu nhóm duy nhất là $1$ (@exr:tnag-ga-gm).

## Nhóm đại số và nhóm con đóng

::: definition def:tnag-algebraic (Nhóm đại số và nhóm hữu hạn)
Một lược đồ nhóm afin $G$ được gọi là một *nhóm đại số* nếu $\mathcal{O}(G)$ là một đại số hữu hạn sinh. Lược đồ nhóm afin $G$ là *hữu hạn* nếu $\mathcal{O}(G)$ hữu hạn chiều. Một đồng cấu $f \colon N \to G$ là một *phép nhúng đóng* nếu $\mathcal{O}(G) \to \mathcal{O}(N)$ là toàn ánh.
:::

Các nhóm trong @ex:tnag-groups đều là nhóm đại số, và các nhóm ở mục 3, 5 và 6 là hữu hạn. Nhóm $D(\Gamma)$ là nhóm đại số khi và chỉ khi $\Gamma$ hữu hạn sinh. Thật vậy, hữu hạn phần tử của $K[\Gamma]$ luôn thuộc $K[\Gamma']$ với một nhóm con hữu hạn sinh $\Gamma'$. Ngược lại, các phần tử sinh của $\Gamma$ và các nghịch đảo của chúng sinh ra đại số $K[\Gamma]$.

Một *iđêan Hopf* của một đại số Hopf giao hoán $A$ là một iđêan $J$ với $\Delta(J) \subseteq J \otimes A + A \otimes J$, $\varepsilon(J) = 0$ và $S(J) \subseteq J$.

::: proposition prop:tnag-closed (Nhóm con đóng là iđêan Hopf)
Cho $G$ là một lược đồ nhóm afin và $A = \mathcal{O}(G)$. Nếu $J$ là một iđêan Hopf của $A$ thì các $g \in G(R)$ thỏa mãn $f(g) = 0$ với mọi $f \in J$ lập thành một nhóm con $N(R)$, và $N$ là một lược đồ nhóm afin với $\mathcal{O}(N) = A/J$. Ngược lại, hạt nhân của một đồng cấu toàn ánh giữa các đại số Hopf $A \to B$ là một iđêan Hopf. Vậy mỗi phép nhúng đóng là một đẳng cấu lên một trong các $N$ này.
:::

::: proof
Hạt nhân của $A \otimes A \to A/J \otimes A/J$ là $J \otimes A + A \otimes J$. Vậy đối với một iđêan Hopf, các ánh xạ $\Delta$, $\varepsilon$ và $S$ cảm sinh các ánh xạ trên $A/J$, và $A/J$ là một đại số Hopf. Các điểm của nó là các đồng cấu $A \to R$ triệt tiêu trên $J$, với tích của $G(R)$. Ngược lại, giả sử $\pi \colon A \to B$ là toàn ánh với hạt nhân $J$. Khi đó $(\pi \otimes \pi) \Delta(J) = \Delta \pi(J) = 0$, nên $\Delta(J)$ là tập con của hạt nhân $J \otimes A + A \otimes J$ của $\pi \otimes \pi$. Ta cũng có $\varepsilon(J) = \varepsilon \pi(J) = 0$ và $\pi S(J) = S \pi(J) = 0$. Khẳng định cuối là $B \cong A/J$.
:::

Chẳng hạn, $\operatorname{SL}_n$ là nhóm con đóng của $\operatorname{GL}_n$ ứng với iđêan $(\det - 1)$. Iđêan $(x^2)$ của $K[x]$ không phải là một iđêan Hopf trong đặc số 0. Ta có $\Delta(x^2) = x^2 \otimes 1 + 2 x \otimes x + 1 \otimes x^2$, và $2 x \otimes x$ khác $0$ trong $K[x]/(x^2) \otimes K[x]/(x^2)$.

::: check chk:tnag-group-schemes
1. Đồng cấu nhóm nào ứng với ánh xạ $K[x, x^{-1}] \to K[x, x^{-1}]$ có $x \mapsto x^2$? Đồng cấu ấy có phải là một phép nhúng đóng không?
2. Cho $f \colon G \to G'$ là một đồng cấu. Vì sao $R \mapsto \ker(G(R) \to G'(R))$ là một nhóm con đóng của $G$?
3. Với những $n$ và những $K$ nào thì $\mu_n$ trên $K$ đẳng cấu với nhóm hằng $\mathbb{Z}/n$?
:::
