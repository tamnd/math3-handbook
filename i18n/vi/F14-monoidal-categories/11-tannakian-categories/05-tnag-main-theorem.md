---
title: "Định lý chính"
source: content/F14-monoidal-categories/11-tannakian-categories/05-tnag-main-theorem.md
source_hash: "d3e1aa1b"
translator: agent
reviewed_by: ""
---

Ta tiếp tục với các cặp $(V, N)$ gồm một không gian hữu hạn chiều và một ánh xạ lũy linh. Trang bị cho $V \otimes W$ ánh xạ $N \otimes 1 + 1 \otimes N$. Điều đó cho ta thêm cấu trúc gì trên đối đại số $B$ của @ex:tnag-nilpotent?

Công thức nhị thức cho ta $(N \otimes 1 + 1 \otimes N)^k = \sum_{i + j = k} \binom{k}{i} N^i \otimes N^j$. Vậy theo @eq:tnag-nilpotent-coaction
$$ \rho(v \otimes w) = \sum_{i, j} N^i v \otimes N^j w \otimes \tbinom{i + j}{i} d_{i + j} . $$
Nếu $B$ là một đại số với $d_i d_j = \binom{i + j}{i} d_{i + j}$ thì tổng này là $\sum v_0 \otimes w_0 \otimes v_1 w_1$. Vậy tích tensor của phạm trù cho ta một phép nhân trên $B$. Trong đặc số 0, ta có $d_i = d_1^i / i!$, nên $B = K[d_1]$ với $d_1$ nguyên thủy. Đó là $\mathcal{O}(\mathbb{G}_a)$, và $r \in R$ tác động lên $V \otimes R$ bởi $\exp(rN)$. Ta đã tìm được nhóm.

::: definition def:tnag-neutral (Phạm trù Tannaka trung hòa)
Cho $K$ là một trường. Một **phạm trù Tannaka trung hòa** trên $K$ là một phạm trù abel $K$-tuyến tính $\mathcal{C}$ với một cấu trúc monoidal đối xứng và cứng sao cho:

- các lớp đẳng cấu của các vật lập thành một tập hợp, hàm tử $\otimes$ là $K$-song tuyến tính trên các cấu xạ, và $\operatorname{End}(I) = K$;
- có một hàm tử khớp, trung thành và $K$-tuyến tính $\omega \colon \mathcal{C} \to \mathsf{Vect}_K$ vừa là monoidal mạnh vừa là *đối xứng*: với phép đổi chỗ $\tau$ của các không gian, ta có $\omega(\sigma_{X, Y}) \circ \varphi_{X, Y} = \varphi_{Y, X} \circ \tau$ với mọi $X$ và $Y$.
:::

Hàm tử $\omega$ là một [[fibre-functor|hàm tử thớ]]. Theo @cor:rgpv-faithful, các giá trị của $\omega$ hữu hạn chiều, và $\omega$ tự động là trung thành. Theo @thm:tnag-comodules, phạm trù $\operatorname{Rep}_K(G)$ của một lược đồ nhóm afin là một ví dụ.

Với $R$ trong $\mathsf{CAlg}_K$, gọi $\omega_R$ là hàm tử $X \mapsto \omega(X) \otimes R$ đến phạm trù $\mathsf{Mod}_R$ các $R$-môđun. Hàm tử này là monoidal mạnh đối với $\otimes_R$. Gọi $\operatorname{Aut}^{\otimes}(\omega)(R)$ là nhóm các đẳng cấu tự nhiên monoidal $\omega_R \Rightarrow \omega_R$. Một phần tử của nhóm này là một họ các tự đẳng cấu $R$-tuyến tính $\theta_X$ của $\omega(X) \otimes R$, tự nhiên và thỏa mãn $\theta_{X \otimes Y} = \theta_X \otimes_R \theta_Y$ và $\theta_I = 1$, trong đó ta đồng nhất qua $\varphi$ và $\varphi_0$. Một đồng cấu $R \to R'$ cho ta ánh xạ $\operatorname{Aut}^{\otimes}(\omega)(R) \to \operatorname{Aut}^{\otimes}(\omega)(R')$ bởi $- \otimes_R R'$.

::: theorem thm:tnag-deligne-milne (Dựng lại một nhóm từ phạm trù của nó)
Cho $\mathcal{C}$ là một phạm trù Tannaka trung hòa trên một trường $K$ với hàm tử $\omega$ trong @def:tnag-neutral.

1. Hàm tử $G = \operatorname{Aut}^{\otimes}(\omega) \colon \mathsf{CAlg}_K \to \mathsf{Grp}$ là một lược đồ nhóm afin trên $K$.
2. Nhóm $G(R)$ tác động lên $\omega(X) \otimes R$ với mỗi $X$, và với các tác động này, $\omega$ trở thành một tương đương $\mathcal{C} \to \operatorname{Rep}_K(G)$ giữa các phạm trù monoidal đối xứng.
:::

*Kế hoạch của chứng minh.* Ta bắt đầu với đối đại số $B$ của @thm:tnag-coalgebra. Tích tensor của $\mathcal{C}$ cho ta một phép nhân trên $B$, và phép đối xứng làm cho phép nhân này giao hoán. Một đồng cấu đại số $B \to R$ là một họ monoidal trên $R$. Các vật đối ngẫu làm cho mỗi họ như thế khả nghịch, và từ đó ta được ánh xạ đối cực. Xem @fig:tnag-main.

::: figure fig:tnag-main {fig=f14-tnag-main width=0.95}
Các bước của định lý chính. Phía trên: cấu trúc của phạm trù được dùng ở mỗi bước. Phía dưới: những gì cấu trúc ấy cho ta đối với $B$. Hộp cuối cùng là lược đồ nhóm $G$ với $\mathcal{O}(G) = B$.
:::

::: lemma lem:tnag-two-variables (Hai và ba vật)
Cho $\mathcal{C}$, $\omega$, $B$ và $\rho$ như trong @thm:tnag-coalgebra. Với mỗi không gian vectơ $V$, mỗi họ ánh xạ tuyến tính $\theta_{X, Y} \colon \omega(X) \otimes \omega(Y) \to \omega(X) \otimes \omega(Y) \otimes V$ tự nhiên theo $X$ và theo $Y$ có dạng
$$ v \otimes w \mapsto \sum v_0 \otimes w_0 \otimes u(v_1 \otimes w_1) $$ {#eq:tnag-two-variables}
với đúng một ánh xạ tuyến tính $u \colon B \otimes B \to V$. Khẳng định tương tự đúng cho ba vật và các ánh xạ tuyến tính $B \otimes B \otimes B \to V$.
:::

::: proof
Cố định $Y$ và đặt $E_Y = \operatorname{Hom}_K(\omega(Y), \omega(Y) \otimes V)$. Vì $\omega(Y)$ hữu hạn chiều nên $\operatorname{Hom}_K(\omega(Y), \omega(X) \otimes \omega(Y) \otimes V) = \omega(X) \otimes E_Y$. Vậy $\theta_{-, Y}$ là một phép biến đổi tự nhiên $\omega \to \omega \otimes E_Y$. Theo @eq:tnag-universal, phép biến đổi này được cho bởi đúng một ánh xạ tuyến tính $u_Y \colon B \to E_Y$. Cho $t \colon Y \to Y'$ là một cấu xạ. Vì $\theta$ tự nhiên theo $Y$ nên hai ánh xạ tuyến tính $b \mapsto (\omega(t) \otimes 1) \circ u_Y(b)$ và $b \mapsto u_{Y'}(b) \circ \omega(t)$ xác định cùng một phép biến đổi tự nhiên theo $X$. Theo tính duy nhất, chúng bằng nhau. Vậy với mỗi $b \in B$, các ánh xạ $u_Y(b)$ tự nhiên theo $Y$, và theo @eq:tnag-universal, chúng được cho bởi đúng một phần tử của $\operatorname{Hom}_K(B, V)$. Phần tử này phụ thuộc tuyến tính vào $b$, và ta được một ánh xạ tuyến tính $B \to \operatorname{Hom}_K(B, V)$, tức là $u \colon B \otimes B \to V$. Với ba vật, ta cố định vật thứ ba rồi lặp lại bước này. Đây là phép đổi thứ tự các mút (end) của @thm:cody-fubini, làm bằng tay.
:::

*Chứng minh của @thm:tnag-deligne-milne.* Cho $B$ và $\rho$ như trong @thm:tnag-coalgebra. Ta đồng nhất $\omega(X) \otimes \omega(Y)$ với $\omega(X \otimes Y)$ qua $\varphi$.

*Bước 1: phép nhân.* Đối tác động $\rho_{X \otimes Y}$ tự nhiên theo $X$ và $Y$. Theo @lem:tnag-two-variables, có đúng một ánh xạ tuyến tính $B \otimes B \to B$, viết như một tích, với
$$ \rho_{X \otimes Y}(v \otimes w) = \sum v_0 \otimes w_0 \otimes v_1 w_1 . $$ {#eq:tnag-product}
Đẳng cấu $\varphi_0$ đồng nhất $\omega(I)$ với $K$. Vậy có một phần tử $e \in B$ với $\rho_I(1) = 1 \otimes e$.

*Bước 2: $B$ là một song đại số giao hoán.* Mỗi luật là một đẳng thức giữa hai họ tự nhiên, và ta dùng tính duy nhất trong @lem:tnag-two-variables.

- *Tính kết hợp.* Phép kết hợp là một cấu xạ của $\mathcal{C}$, và theo @eq:mnct-lax-assoc, $\omega$ đưa nó đến phép kết hợp của các không gian. Vì $\rho$ là tự nhiên nên $\sum v_0 \otimes w_0 \otimes z_0 \otimes (v_1 w_1) z_1 = \sum v_0 \otimes w_0 \otimes z_0 \otimes v_1 (w_1 z_1)$. Vậy $(ab)c = a(bc)$ trong $B$.
- *Đơn vị.* Cấu xạ $\lambda_X \colon I \otimes X \to X$ và @eq:mnct-lax-unit cho ta $\sum v_0 \otimes e v_1 = \sum v_0 \otimes v_1$. Theo @eq:tnag-universal, $eb = b$. Tương tự, $be = b$. Vậy $e$ là đơn vị của $B$, và từ đây trở đi ta viết $1$ thay cho nó.
- *Tính giao hoán.* Phép đối xứng $\sigma_{X, Y}$ là một cấu xạ của $\mathcal{C}$, và $\omega(\sigma_{X, Y})$ là phép đổi chỗ. Vậy $\sum w_0 \otimes v_0 \otimes v_1 w_1 = \sum w_0 \otimes v_0 \otimes w_1 v_1$, và $ab = ba$.
- *Phép đối nhân.* Ta thay @eq:tnag-product vào luật $(1 \otimes \Delta) \rho = (\rho \otimes 1) \rho$ cho $X \otimes Y$. Ta được $\sum v_0 \otimes w_0 \otimes \Delta(v_1 w_1) = \sum v_0 \otimes w_0 \otimes v_1 w_1 \otimes v_2 w_2$. Vậy $\Delta(ab) = \Delta(a) \Delta(b)$. Luật $(1 \otimes \varepsilon) \rho = 1$ cho ta $\varepsilon(ab) = \varepsilon(a) \varepsilon(b)$. Đối tác động trên $\omega(I) = K$ cho ta $\Delta(1) = 1 \otimes 1$ và $\varepsilon(1) = 1$.

*Bước 3: các điểm là các họ monoidal.* Cho $R$ là một đại số giao hoán. Một ánh xạ $R$-tuyến tính của $\omega(X) \otimes R$ được cho bởi một ánh xạ $K$-tuyến tính $\omega(X) \to \omega(X) \otimes R$. Vậy theo @eq:tnag-universal với $V = R$, các phép biến đổi tự nhiên $\omega_R \Rightarrow \omega_R$ là các họ
$$ \theta^u_X(v \otimes 1) = \sum v_0 \otimes u(v_1) , \qquad u \in \operatorname{Hom}_K(B, R) . $$
Ta có $\theta^u \theta^{u'}(v \otimes 1) = \sum v_0 \otimes u(v_1) u'(v_2)$. Vậy phép hợp thành là tích chập $u * u'$, và $\theta^u = 1$ khi $u = \eta_R \circ \varepsilon$. Theo @eq:tnag-product
$$ \theta^u_{X \otimes Y}(v \otimes w) = \sum v_0 \otimes w_0 \otimes u(v_1 w_1) , \qquad (\theta^u_X \otimes_R \theta^u_Y)(v \otimes w) = \sum v_0 \otimes w_0 \otimes u(v_1) u(w_1) . $$
Theo @lem:tnag-two-variables, hai vế này bằng nhau với mọi $X$ và $Y$ khi và chỉ khi $u(ab) = u(a) u(b)$ với mọi $a, b \in B$. Điều kiện $\theta^u_I = 1$ là $u(1) = 1$. Vậy các phép biến đổi tự nhiên monoidal $\omega_R \Rightarrow \omega_R$ là các đồng cấu đại số $B \to R$ với tích chập.

*Bước 4: ánh xạ đối cực.* Mỗi vật của $\mathcal{C}$ có một vật đối ngẫu trái, và $\omega_R$ là monoidal mạnh. Theo @thm:rgpv-transformation-iso, mỗi phép biến đổi tự nhiên monoidal $\omega_R \Rightarrow \omega_R$ là một đẳng cấu. Vậy $\operatorname{Hom}(B, R)$ là nhóm $\operatorname{Aut}^{\otimes}(\omega)(R)$. Với $R = B$, ánh xạ đồng nhất $1_B$ có một nghịch đảo $S$ trong nhóm này. Điều đó nói rằng $S * 1_B = \eta \circ \varepsilon = 1_B * S$, nên $S$ là một ánh xạ đối cực. Do đó $B$ là một đại số Hopf giao hoán. Theo @thm:tnag-hopf, hàm tử $G = \operatorname{Aut}^{\otimes}(\omega)$ là một lược đồ nhóm afin với $\mathcal{O}(G) = B$. Đó là khẳng định 1.

*Bước 5: phép tương đương.* Theo @thm:tnag-comodules, các $B$-đối môđun hữu hạn chiều là các vật của $\operatorname{Rep}_K(G)$, và theo bước 3, tác động của $G(R)$ lên $\omega(X) \otimes R$ là tác động đã cho. Vậy @thm:tnag-coalgebra nói rằng $\omega$ cho ta một tương đương $\mathcal{C} \to \operatorname{Rep}_K(G)$. Theo @eq:tnag-product và $\rho_I(1) = 1 \otimes 1$, các ánh xạ $\varphi$ và $\varphi_0$ là các đẳng cấu giữa các biểu diễn. Vậy tương đương này là monoidal mạnh, và nó là đối xứng vì $\omega$ là đối xứng. Theo @thm:mnct-equivalence, một tựa nghịch đảo của nó cũng là monoidal mạnh.

Nếu không có phép đối xứng, ta vẫn được một song đại số $B$, và $B$ không nhất thiết giao hoán. Nếu có những vật không có đối ngẫu, nhưng mọi giá trị của $\omega$ đều hữu hạn chiều, thì nói chung $\operatorname{Hom}(B, R)$ chỉ là một vị nhóm. Chẳng hạn, các không gian phân bậc với các bậc $0, 1, 2, \dots$ cho ta $B = K[x]$ với $\Delta(x) = x \otimes x$. Ở đây $\operatorname{Hom}(B, R)$ là tập hợp $R$ với phép nhân của $R$, và một đường thẳng ở bậc 1 không có đối ngẫu trong phạm trù này.

## Chiều ngược lại

Ta lấy phạm trù của một nhóm rồi quên nhóm ấy đi. Ta có được lại đúng nhóm ban đầu không?

::: theorem thm:tnag-recover (Một lược đồ nhóm được dựng lại từ các biểu diễn của nó)
Cho $G$ là một lược đồ nhóm afin trên một trường $K$ bất kỳ, và $\omega$ là hàm tử quên của $\operatorname{Rep}_K(G)$. Ánh xạ $G(R) \to \operatorname{Aut}^{\otimes}(\omega)(R)$ đưa $g$ đến họ các tác động của $g$ lên các không gian $V \otimes R$ là một đẳng cấu nhóm với mỗi $R$. Vậy $G \cong \operatorname{Aut}^{\otimes}(\omega)$.
:::

::: proof
Đặt $A = \mathcal{O}(G)$. Ta chỉ ra rằng $A$ với các đối tác động $\rho_X \colon X \to X \otimes A$ có tính chất @eq:tnag-universal.

*Toàn ánh.* Cho $\theta \colon \omega \to \omega \otimes V$ là một phép biến đổi tự nhiên. Đối môđun chính quy $A$ là hợp của các đối môđun con hữu hạn chiều $U$ của nó. Theo tính tự nhiên đối với các phép nhúng, các ánh xạ $\theta_U$ ghép lại thành một ánh xạ tuyến tính $\theta_A \colon A \to A \otimes V$. Nếu $h \colon X \to A$ là một ánh xạ đối môđun và $X$ hữu hạn chiều thì $\theta_A \circ h = (h \otimes 1) \circ \theta_X$, vì $h(X)$ là một trong các $U$. Đặt $u = (\varepsilon \otimes 1) \circ \theta_A \colon A \to V$. Với một dạng tuyến tính $\xi$ trên $X$, đặt $h_\xi = (\xi \otimes 1) \circ \rho_X \colon X \to A$. Đây là một ánh xạ đối môđun, vì
$$ \Delta \circ h_\xi = (\xi \otimes 1 \otimes 1) (1 \otimes \Delta) \rho_X = (\xi \otimes 1 \otimes 1) (\rho_X \otimes 1) \rho_X = (h_\xi \otimes 1) \circ \rho_X . $$
Ta cũng có $\varepsilon \circ h_\xi = \xi$. Vậy
$$ (\xi \otimes 1) \circ \theta_X = (\varepsilon \otimes 1)(h_\xi \otimes 1) \, \theta_X = (\varepsilon \otimes 1) \, \theta_A \, h_\xi = u \circ h_\xi = (\xi \otimes 1) (1 \otimes u) \rho_X . $$
Đẳng thức này đúng với mọi $\xi$, do đó $\theta_X = (1 \otimes u) \circ \rho_X$.

*Đơn ánh.* Giả sử $(1 \otimes u) \circ \rho_X = 0$ với mọi $X$, và lấy $a \in A$. Lấy một đối môđun con hữu hạn chiều $U$ với $a \in U$. Với $X = U$ và $\xi = \varepsilon$, ta có $h_\varepsilon(a) = (\varepsilon \otimes 1) \Delta(a) = a$. Vậy $u(a) = u(h_\varepsilon(a)) = 0$, và $u = 0$.

Vậy cặp $(A, \rho)$ là cặp $(B, \rho)$ của @thm:tnag-coalgebra đối với $\operatorname{Rep}_K(G)$. Phép nhân của $A$ thỏa mãn @eq:tnag-product theo định nghĩa của tích tensor các đối môđun, và $\rho_I(1) = 1 \otimes 1$. Vậy đó là phép nhân của $B$. Theo bước 3 ở trên, các họ monoidal trên $R$ là các đồng cấu $g \colon A \to R$, tác động bởi $v \otimes 1 \mapsto \sum v_0 \otimes v_1(g)$. Đó là các tác động của các phần tử $g \in G(R)$.
:::

Vậy cho một lược đồ nhóm afin trên $K$ cũng chính là cho một phạm trù Tannaka trung hòa trên $K$ cùng với một $\omega$ đã chọn.

::: check chk:tnag-main-theorem
1. Trong đặc số $p$, phép nhân ở đầu mục này cho ta $d_1^p = 0$. Hãy chỉ ra điều này. Vì sao trong trường hợp này nhóm không phải là $\mathbb{G}_a$?
2. Bước nào của chứng minh dùng các vật đối ngẫu?
:::
