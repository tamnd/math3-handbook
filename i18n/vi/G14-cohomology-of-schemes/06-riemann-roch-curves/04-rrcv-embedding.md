---
title: "Ánh xạ vào không gian xạ ảnh"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/04-rrcv-embedding.md
source_hash: "7566304b"
translator: agent
reviewed_by: ""
---

## Một tiêu chuẩn cho tính rất dồi dào

Một phân thớ đường sinh bởi các lát cắt của nó cho ta một cấu xạ vào một không gian xạ ảnh (@thm:lbd-maps). Trên một đường cong, cấu xạ này là hữu hạn hoặc là hằng.

::: lemma lem:rrcv-finite (Các cấu xạ từ một đường cong) {lean="none: được để lại cho một lượt sau"}
Cho $C$ là một đường cong nguyên trên một trường $k$, cho $Y$ là một lược đồ tách và có kiểu hữu hạn trên $k$, và cho $f : C \to Y$ là một $k$-cấu xạ mà ảnh không phải là một điểm. Khi đó $f$ là hữu hạn.
:::

::: proof
Lược đồ $C$ là riêng trên $k$ và $Y$ là tách, nên $f$ là riêng (@prop:vlc-proper-rules). Theo @thm:sfin-proper, bó $f_\ast\mathcal{O}_C$ là mạch lạc. Vậy chỉ cần chỉ ra rằng $f$ là afin.

Cho $y \in Y$ là một điểm đóng. Khi đó $S = f^{-1}(y)$ là một tập con đóng của $C$ và không phải là toàn bộ $C$, nên $S$ là một tập hữu hạn các điểm đóng.

*Tập $S$ là tập con của một tập con mở afin của $C$.* Nếu $S$ rỗng, ta lấy $U = \emptyset$. Nếu $S$ khác rỗng, cho $C \subset \mathbb{P}^N_k$ là một phép nhúng đóng, và gọi $\mathcal{J}$ là bó iđêan trong $\mathbb{P}^N_k$ của $S$ với cấu trúc rút gọn. Theo @thm:sfin-serre, có một $m \geq 1$ với $H^1(\mathbb{P}^N_k, \mathcal{J}(m)) = 0$. Vậy không gian các dạng bậc $m$ ánh xạ toàn ánh lên $\bigoplus_{P \in S}\kappa(P)$, và có một dạng $F$ không có không điểm nào trong $S$. Đặt $U = C \cap D_+(F)$. Đây là một lược đồ con đóng của lược đồ afin $D_+(F)$, nên $U$ là afin, và $U$ chứa $S$.

*Các thớ của $f$ ở gần $y$ là tập con của $U$.* Tập $f(C \setminus U)$ là đóng, vì $f$ là riêng, và tập này không chứa $y$. Cho $V$ là một lân cận mở afin của $y$ không gặp tập đó. Khi đó $f^{-1}(V) \subseteq U$, nên $f^{-1}(V) = U \times_Y V$. Đây là một lược đồ con đóng của lược đồ afin $U \times_k V$, vì $Y$ là tách. Vậy $f^{-1}(V)$ là afin.

Mỗi tập con đóng khác rỗng của $Y$ đều chứa một điểm đóng. Vậy các tập $V$ phủ $Y$, và $f$ là afin (@thm:mph-affine-local).
:::

::: lemma lem:rrcv-test (Tiêu chuẩn hai điểm) {lean="none: Mathlib không có các hệ tuyến tính đầy đủ trên một đường cong"}
Cho $C$ là một đường cong trơn nguyên trên một trường đóng đại số $k$ và $\mathcal{L}$ là một bó khả nghịch trên $C$.

1. Bó $\mathcal{L}$ sinh bởi các lát cắt của nó khi và chỉ khi $h^0(\mathcal{L}(-P)) = h^0(\mathcal{L}) - 1$ với mọi điểm $P$.
2. Bó $\mathcal{L}$ là rất dồi dào khi và chỉ khi $h^0(\mathcal{L}(-P - Q)) = h^0(\mathcal{L}) - 2$ với mọi điểm $P$ và $Q$, trong đó cho phép $P = Q$. Trong trường hợp này, các lát cắt của $\mathcal{L}$ cho ta một phép nhúng đóng vào $\mathbb{P}^n_k$ với $n = h^0(\mathcal{L}) - 1$.
:::

::: proof

1. Không gian $H^0(\mathcal{L}(-P))$ là hạt nhân của $H^0(\mathcal{L}) \to \mathcal{L} \otimes \kappa(P) = k$. Ánh xạ này là toàn ánh khi và chỉ khi các lát cắt sinh ra $\mathcal{L}$ ở gần $P$ (@prop:qcoh-nakayama).
2. Cho $\mathcal{L} = i^\ast\mathcal{O}(1)$ với một phép nhúng $i$, và gọi $Z$ là lược đồ con đóng của ước $P + Q$. Có một dạng tuyến tính khác $0$ tại cả $P$ lẫn $Q$. Ta chia cho dạng này. Nếu $P \neq Q$ thì có một dạng tuyến tính tách $i(P)$ và $i(Q)$. Nếu $P = Q$ thì các tọa độ afin triệt tiêu tại $P$ sinh ra iđêan tối đại của $\mathcal{O}_{C, P}$, nên có một tọa độ trong số đó khác $0$ trên $Z$. Trong cả hai trường hợp, $H^0(\mathcal{L}) \to H^0(\mathcal{L}|_Z)$ là toàn ánh lên một không gian có số chiều $2$, và hạt nhân của nó là $H^0(\mathcal{L}(-P - Q))$.

   Đảo lại, giả sử điều kiện này được thỏa mãn. Mỗi điểm làm $h^0$ giảm nhiều nhất là $1$, nên $h^0(\mathcal{L}(-P)) = h^0(\mathcal{L}) - 1$, và $\mathcal{L}$ sinh bởi các lát cắt của nó. Gọi $\varphi : C \to \mathbb{P}^n$ là cấu xạ ứng với một cơ sở. Nếu $P \neq Q$ thì có một lát cắt bằng $0$ tại $P$ và khác $0$ tại $Q$. Vậy $\varphi$ là đơn ánh trên các điểm đóng, và $\varphi$ là hữu hạn theo @lem:rrcv-finite. Gọi $A$ là vành địa phương của $\mathbb{P}^n$ tại $\varphi(P)$, và đặt $B = \mathcal{O}_{C, P}$. Vì $P$ là điểm duy nhất nằm trên $\varphi(P)$, vành $B$ là thớ của $\varphi_\ast\mathcal{O}_C$ tại $\varphi(P)$, và $B$ là một $A$-môđun hữu hạn. Có một lát cắt có tại $P$ một không điểm cấp đúng bằng $1$. Vậy $\mathfrak{m}_AB = \mathfrak{m}_B$ và $B/\mathfrak{m}_AB = k$. Theo @thm:jrad-nakayama, $A \to B$ là toàn ánh. Vậy $\varphi$ là một phép nhúng đóng.
:::

::: theorem thm:rrcv-embedding (Các bậc 2g và 2g + 1) {lean="none: Mathlib không có các hệ tuyến tính đầy đủ trên một đường cong"}
Cho $C$ là một đường cong trơn liên thông hình học có giống $g$ trên một trường $k$, và cho $\mathcal{L}$ là một bó khả nghịch trên $C$.

1. Nếu $\deg\mathcal{L} \geq 2g$ thì $\mathcal{L}$ sinh bởi các lát cắt của nó.
2. Nếu $\deg\mathcal{L} \geq 2g + 1$ thì $\mathcal{L}$ là rất dồi dào, và các lát cắt của nó cho ta một phép nhúng đóng vào $\mathbb{P}^n_k$ với $n = \deg\mathcal{L} - g$.
:::

::: proof
Trước hết cho $k$ là đóng đại số. Nếu $\deg\mathcal{L} \geq 2g$ thì các bậc của $\mathcal{L}$ và của $\mathcal{L}(-P)$ đều lớn hơn $2g - 2$. Theo @cor:rrcv-vanishing, với cả hai bó này $h^0$ bằng $\deg + 1 - g$, và ta áp dụng được @lem:rrcv-test. Nếu $\deg\mathcal{L} \geq 2g + 1$ thì điều này cũng đúng với $\mathcal{L}(-P - Q)$.

Với $k$ tổng quát, gọi $\bar{k}$ là một bao đóng đại số. Đối đồng điều giao hoán với phép đổi cơ sở này (@thm:cech-flat-base-change), và bậc không thay đổi. Ánh xạ $H^0(\mathcal{L}) \otimes \mathcal{O}_C \to \mathcal{L}$ là toàn ánh, vì nó là toàn ánh trên $\bar{k}$ và phép đổi cơ sở này là phẳng trung thành. Vậy ta được một cấu xạ $\varphi : C \to \mathbb{P}^n_k$ trở thành một phép nhúng đóng trên $\bar{k}$. Cấu xạ này là hữu hạn theo @lem:rrcv-finite, và $\mathcal{O}_{\mathbb{P}^n} \to \varphi_\ast\mathcal{O}_C$ là toàn ánh, vì nó là toàn ánh trên $\bar{k}$.
:::

Cả hai cận đều là tốt nhất có thể. Cho $g \geq 1$ và cho $P, Q$ là các điểm trên $C$, với $k$ đóng đại số. Bó $\Omega_C(P)$ có bậc $2g - 1$, và $h^0(\Omega_C(P)) = g = h^0(\Omega_C)$. Vậy mọi lát cắt của bó này đều triệt tiêu tại $P$. Bó $\Omega_C(P + Q)$ có bậc $2g$ và $h^0 = g + 1$. Vì $h^0(\Omega_C) = g$ chứ không phải $g - 1$, bó này không là rất dồi dào, theo @lem:rrcv-test.

## Giống không

::: proposition prop:rrcv-genus-zero (Giống không) {lean="none: Mathlib không có giống của một đường cong"}
Cho $C$ là một đường cong trơn liên thông hình học có giống $0$ trên một trường $k$.

1. Đường cong $C$ đẳng cấu với một đường conic trơn, tức là một đường cong phẳng bậc $2$ trong $\mathbb{P}^2_k$.
2. Đường cong $C$ đẳng cấu với $\mathbb{P}^1_k$ khi và chỉ khi $C$ có một điểm hữu tỉ, và cũng khi và chỉ khi có một bó khả nghịch trên $C$ có bậc lẻ.
:::

::: proof

1. Đối ngẫu của $\Omega_C$ có bậc $2 \geq 2g + 1$. Bó này cho ta một phép nhúng đóng vào $\mathbb{P}^2_k$. Ảnh là một đường cong phẳng nguyên có một bậc $d$ nào đó, và trên ảnh này $\mathcal{O}(1)$ có bậc $d$ theo @eq:rrcv-plane-degree. Vậy $d = 2$.
2. Đường thẳng xạ ảnh có một điểm hữu tỉ, và nếu $P$ là một điểm hữu tỉ của $C$ thì $\mathcal{O}_C(P)$ có bậc $1$. Nếu $\mathcal{L}$ có bậc lẻ $2n + 1$ thì $\mathcal{L} \otimes \Omega_C^{\otimes n}$ có bậc $1$. Theo @thm:rrcv-embedding, bó này cho ta một phép nhúng đóng $C \to \mathbb{P}^1_k$. Đây là một đẳng cấu, vì cả hai lược đồ đều nguyên và có số chiều $1$.
:::

Đường conic $x^2 + y^2 + z^2 = 0$ trên $\mathbb{R}$ không có điểm hữu tỉ nào. Vậy nó không đẳng cấu với $\mathbb{P}^1_{\mathbb{R}}$ (@ex:flm-conic), và mọi phân thớ đường trên nó đều có bậc chẵn. Trên một trường đóng đại số, mọi đường cong trơn liên thông có giống $0$ đều là $\mathbb{P}^1$.

## Giống một

::: proposition prop:rrcv-genus-one (Giống một với một điểm hữu tỉ) {lean="none: Mathlib có các đường cong Weierstrass, nhưng không có giống của một đường cong"}
Cho $E$ là một đường cong trơn liên thông hình học có giống $1$ trên một trường $k$, với một điểm hữu tỉ $O$.

1. Có các hàm $x \in L(2O)$ và $y \in L(3O)$ sao cho $(x : y : 1)$ là một đẳng cấu từ $E$ lên toàn bộ đường bậc ba phẳng
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 , \qquad a_i \in k . $$ {#eq:rrcv-weierstrass}
   Nói riêng, đường bậc ba này là trơn. Điểm $O$ được biến thành $(0 : 1 : 0)$.
2. Ánh xạ $P \mapsto \mathcal{O}_E(P - O)$ là một song ánh từ tập $E(k)$ các điểm hữu tỉ lên nhóm $\operatorname{Pic}^0(E)$ các lớp bậc $0$. Vậy $E(k)$ là một nhóm abel với phần tử không $O$. Trong nhóm này, ta có $P + Q + R = O$ khi và chỉ khi $P, Q, R$ là giao của $E$ với một đường thẳng, tính cả bội.
:::

::: proof

1. Ở đây $2g - 2 = 0$. Vậy $h^0(nO) = n$ với $n \geq 1$ theo @cor:rrcv-vanishing. Chọn $x$ trong $L(2O)$ nhưng không thuộc $L(O) = k$, và chọn $y$ trong $L(3O)$ nhưng không thuộc $L(2O)$. Bảy hàm
$$ 1, \quad x, \quad y, \quad x^2, \quad xy, \quad x^3, \quad y^2 $$
   có tại $O$ các cực điểm cấp $0, 2, 3, 4, 5, 6, 6$, và chúng thuộc $L(6O)$, một không gian có số chiều $6$. Vậy có một hệ thức tuyến tính giữa chúng. Các hàm có cấp cực điểm khác nhau thì độc lập tuyến tính, nên trong hệ thức này xuất hiện $cy^2 - c'x^3$ với $c, c' \neq 0$. Thay $x$ bằng $cc'x$ và $y$ bằng $cc'^2y$, rồi chia cho $c^3c'^4$. Ta được @eq:rrcv-weierstrass.

   Bó $\mathcal{O}_E(3O)$ có bậc $3 = 2g + 1$. Vậy cơ sở $x, y, 1$ của $L(3O)$ cho ta một phép nhúng đóng vào $\mathbb{P}^2_k$. Ảnh là một đường cong nguyên, tập không điểm của một dạng bất khả quy $G$ bậc $3$. Dạng bậc ba của @eq:rrcv-weierstrass triệt tiêu trên ảnh này, nên nó là $G$ nhân với một hằng số. Tại $O$, trong ba hàm này, hàm $y$ có cực điểm cấp lớn nhất, nên $O$ được biến thành $(0 : 1 : 0)$.
2. Cho $\mathcal{L}$ có bậc $0$. Khi đó $h^0(\mathcal{L}(O)) = 1$. Vậy có đúng một ước hữu hiệu $D$ với $\mathcal{O}_E(D) \cong \mathcal{L}(O)$. Bậc của ước này là $1$, nên đó là một điểm hữu tỉ $P$. Điều này chứng minh khẳng định về song ánh. Các đường thẳng cắt ra trên $E$ các ước của các lát cắt của $\mathcal{O}_E(3O)$. Vậy $P + Q + R$ là giao của $E$ với một đường thẳng khi và chỉ khi $\mathcal{O}_E(P + Q + R) \cong \mathcal{O}_E(3O)$, tức là khi và chỉ khi tổng của ba lớp bằng $0$.
:::

::: check chk:rrcv-embedding

1. Cho $C$ có giống $2$, trên một trường đóng đại số. Bậc nhỏ nhất mà với bậc đó mọi phân thớ đường đều rất dồi dào là bao nhiêu, và khi đó phân thớ đường ánh xạ $C$ vào $\mathbb{P}^n$ nào?
2. Cho $E$ là một đường bậc ba như trong @eq:rrcv-weierstrass, trên một trường đóng đại số. Ánh xạ $x : E \to \mathbb{P}^1$ trông như thế nào ở trên $\infty$, và bậc của nó là bao nhiêu?
3. Cho $C$ là một đường cong trơn liên thông hình học có giống $0$ trên $\mathbb{Q}$ với một điểm bậc $3$. Có phải $C \cong \mathbb{P}^1$ không?
:::
