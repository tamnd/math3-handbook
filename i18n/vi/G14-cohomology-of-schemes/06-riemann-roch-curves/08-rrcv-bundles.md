---
title: "Các phân thớ vectơ trên một đường cong"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/08-rrcv-bundles.md
source_hash: "93416678"
translator: agent
reviewed_by: ""
---

## Quy về các phân thớ đường

Trên $\mathbb{P}^1$, mỗi phân thớ vectơ là một tổng của các phân thớ đường (@thm:cpsp-splitting). Trên các đường cong khác, điều này sai. Nhưng mỗi phân thớ có một bộ lọc với các thương là phân thớ đường.

::: proposition prop:rrcv-filtration (Bộ lọc bởi các phân thớ đường) {lean="none: được để lại cho một lượt sau"}
Cho $C$ là một đường cong nguyên chính quy trên một trường $k$, và cho $\mathcal{E}$ là một bó tự do địa phương hạng $r \geq 1$ trên $C$.

1. Có các bó con tự do địa phương $0 = \mathcal{E}_0 \subset \mathcal{E}_1 \subset \dots \subset \mathcal{E}_r = \mathcal{E}$ sao cho mọi $\mathcal{E}_i/\mathcal{E}_{i-1}$ đều khả nghịch.
2. Ta có $\deg\mathcal{E} = \deg(\det\mathcal{E})$.
:::

::: proof

1. Với $m$ lớn, bó $\mathcal{E}(m)$ có một lát cắt khác không (@thm:qcoh-serre). Sai khác việc chọn một cơ sở của $\mathcal{O}_C(m)_\eta$, lát cắt này là một phần tử khác không $s$ của thớ $\mathcal{E}_\eta$ tại điểm tổng quát. Gọi $\mathcal{E}_1 \subset \mathcal{E}$ là bó con gồm mọi lát cắt có mầm tại $\eta$ thuộc đường thẳng $K(C)s$. Khi đó $\mathcal{E}/\mathcal{E}_1$ là không xoắn, vì nó là một bó con của $\mathcal{E}_\eta/K(C)s$. Các vành địa phương tại các điểm đóng là các vành định giá rời rạc, và trên các vành này, các môđun hữu hạn sinh không xoắn là tự do. Vậy $\mathcal{E}_1$ là khả nghịch, và $\mathcal{E}/\mathcal{E}_1$ là tự do địa phương hạng $r - 1$. Theo giả thiết quy nạp, thương này có một bộ lọc. Hãy lấy các nghịch ảnh trong $\mathcal{E}$.
2. Bậc là cộng tính (@thm:rrcv-degree), và định thức có tính chất nhân (@lem:smo-det). Vậy cả hai vế đều là $\sum_i\deg(\mathcal{E}_i/\mathcal{E}_{i-1})$.
:::

Bó $\mathcal{E}_1$ là *sự bão hòa* của ảnh của lát cắt. Ở đây lát cắt là một ánh xạ $\mathcal{O}_C(-m) \to \mathcal{E}$. Nếu lát cắt có không điểm thì ánh xạ này không là một phân thớ con, và $\mathcal{E}_1$ lớn hơn ảnh của nó. Với một đường cong trơn liên thông hình học có giống $g$, phần 1 của @thm:rrcv-riemann-roch bây giờ nói rằng
$$ h^0(\mathcal{E}) - h^0(\mathcal{E}^\vee \otimes \Omega_C) = \deg(\det\mathcal{E}) + r(1 - g) . $$ {#eq:rrcv-bundles}

Bộ lọc không xác định $\mathcal{E}$. Để thấy còn thiếu gì, ta xét hạng $2$. Một phân thớ với các bước $\mathcal{L}$ và $\mathcal{M}$ là một mở rộng của $\mathcal{M}$ bởi $\mathcal{L}$. Sau khi xoắn với $\mathcal{M}^\vee$, đó là một mở rộng của $\mathcal{O}_C$ bởi $\mathcal{L} \otimes \mathcal{M}^\vee$. Vậy theo @prop:shfc-ext-one, mở rộng này có một lớp trong $H^1(C, \mathcal{L} \otimes \mathcal{M}^\vee)$.

## Phân thớ đầu tiên không chẻ ra

::: proposition prop:rrcv-elliptic-extension (Các mở rộng trên một đường cong có giống một) {lean="none: Mathlib không có đối đồng điều của các bó mạch lạc trên một đường cong xạ ảnh"}
Cho $E$ là một đường cong trơn liên thông hình học có giống $1$ trên một trường $k$.

1. Các lớp tương đương của các mở rộng $0 \to \mathcal{O}_E \to \mathcal{F} \to \mathcal{O}_E \to 0$ lập thành không gian $H^1(E, \mathcal{O}_E)$, có số chiều $1$. Trong mọi mở rộng không chẻ ra, các bó $\mathcal{F}$ đều đẳng cấu với nhau. Ta viết $\mathcal{F}_2$ cho bó này.
2. Ta có $\deg\mathcal{F}_2 = 0$ và $h^0(\mathcal{F}_2) = h^1(\mathcal{F}_2) = 1$.
3. Cho $\mathcal{L} \subset \mathcal{F}_2$ là một bó con khả nghịch. Khi đó $\deg\mathcal{L} \leq 0$, và bậc chỉ bằng $0$ đối với bó con $\mathcal{O}_E$ của mở rộng. Vậy $\mathcal{F}_2$ không là tổng trực tiếp của hai bó khả nghịch.
:::

::: proof

1. Khẳng định thứ nhất là @prop:shfc-ext-one, và $h^1(\mathcal{O}_E) = 1$. Cho $0 \to \mathcal{O}_E \xrightarrow{i} \mathcal{F} \xrightarrow{q} \mathcal{O}_E \to 0$ có lớp $c$, và cho $\lambda \in k^\times$. Dãy với cùng bó $\mathcal{F}$ và với các ánh xạ $i$ và $\lambda^{-1}q$ là khớp. Một lát cắt địa phương được $q$ biến thành $\lambda$ thì được $\lambda^{-1}q$ biến thành $1$. Vậy mở rộng này có lớp $\lambda c$. Vì $\dim_k H^1(E, \mathcal{O}_E) = 1$, mỗi lớp khác không đều có dạng $\lambda c$ với cùng một $c \neq 0$.
2. Bậc là cộng tính. Dãy khớp dài bắt đầu bằng $0 \to k \to H^0(\mathcal{F}_2) \to k \xrightarrow{\delta} H^1(\mathcal{O}_E)$, và $\delta(1) = c \neq 0$. Vậy $h^0(\mathcal{F}_2) = 1$, và $\chi(\mathcal{F}_2) = 0$.
3. Nếu $q$ bằng $0$ trên $\mathcal{L}$ thì $\mathcal{L} \subseteq i(\mathcal{O}_E)$. Vậy $\deg\mathcal{L} \leq 0$, và đẳng thức chỉ xảy ra với $\mathcal{L} = i(\mathcal{O}_E)$ (@cor:rrcv-sections cho $\mathcal{L}^\vee$). Nếu $q$ khác $0$ trên $\mathcal{L}$ thì $\mathcal{L}^\vee$ có một lát cắt khác không. Vậy $\deg\mathcal{L} \leq 0$, và khi đẳng thức xảy ra thì $q : \mathcal{L} \to \mathcal{O}_E$ là một đẳng cấu. Khi đó dãy chẻ ra, và điều này sai. Vậy trong trường hợp này bậc là âm. Trong một tổng trực tiếp $\mathcal{L}_1 \oplus \mathcal{L}_2 = \mathcal{F}_2$, hai bậc có tổng bằng $0$. Vậy cả hai bậc đều bằng $0$, và cả hai hạng tử đều là $i(\mathcal{O}_E)$. Điều này sai.
:::

Nhóm các lớp mở rộng là một đường thẳng, nhưng trên đó chỉ có hai phân thớ (@fig:rrcv-extensions). Một tự đẳng cấu của thương làm lớp di chuyển và giữ nguyên phân thớ.

::: figure fig:rrcv-extensions {fig=g14-rrcv-extensions width=0.9}
Đường thẳng gồm các lớp mở rộng của $\mathcal{O}_E$ bởi $\mathcal{O}_E$. Điểm $0$ là tổng trực tiếp. Mọi điểm khác là các mở rộng khác nhau, và chúng có cùng một phân thớ.
:::

::: example ex:rrcv-two-bundles (Ba phân thớ bậc 0)
Cho $P$ là một điểm hữu tỉ trên $E$. Các phân thớ $\mathcal{O}_E \oplus \mathcal{O}_E$, $\mathcal{F}_2$ và $\mathcal{O}_E(P) \oplus \mathcal{O}_E(-P)$ có cùng hạng $2$ và cùng định thức $\mathcal{O}_E$. Các số $h^0$ của chúng lần lượt là $2$, $1$ và $1$. Phân thớ thứ ba có một bó con bậc $1$, còn $\mathcal{F}_2$ không có bó con bậc $1$ nào. Trên $\mathbb{P}^1$, nhóm $\operatorname{Ext}^1(\mathcal{O}, \mathcal{O}) = H^1(\mathcal{O})$ bằng $0$, nên không có phân thớ nào giống như $\mathcal{F}_2$.
:::

Thương của bậc chia cho hạng, gọi là *độ dốc*, bằng $0$ với cả ba phân thớ. Một phân thớ là *nửa ổn định* nếu không có bó con khác không nào có độ dốc lớn hơn. Hai phân thớ đầu là nửa ổn định, còn phân thớ thứ ba thì không. Trong họ của tất cả các mở rộng, tại lớp $0$ phân thớ nhảy từ $\mathcal{F}_2$ sang $\mathcal{O}_E \oplus \mathcal{O}_E$. Vậy các điểm của một không gian tách không thể là tất cả các lớp đẳng cấu của các phân thớ. Vì thế G23 chỉ xét các phân thớ nửa ổn định và đồng nhất với nhau hai phân thớ như $\mathcal{F}_2$ và $\mathcal{O}_E \oplus \mathcal{O}_E$.

::: check chk:rrcv-bundles

1. Cho $C$ là một đường cong trơn liên thông hình học có giống $g$. Tìm $\chi(\mathcal{E}^\vee \otimes \mathcal{E})$ với $\mathcal{E}$ có hạng $r$.
2. Cho $P$ là một điểm hữu tỉ của $E$. Tìm $h^0(\mathcal{F}_2(P))$ và $h^0(\mathcal{F}_2(-P))$.
3. Bước nào trong chứng minh của @prop:rrcv-filtration không còn đúng trên một đường cong có một điểm nút?
:::
