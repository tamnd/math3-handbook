---
title: "Các cấu xạ riêng"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/05-sfin-proper.md
source_hash: "4857f091"
translator: agent
reviewed_by: ""
---

## Dựng các bó từ một ít mảnh

Một nhóm abel hữu hạn như $\mathbb{Z}/12$ được dựng từ $\mathbb{F}_2, \mathbb{F}_2, \mathbb{F}_3$ bằng hai phép mở rộng. Ta hãy dùng $\mathbb{Z}$ thay cho các trường: dãy $0 \to \mathbb{Z} \xrightarrow{12} \mathbb{Z} \to \mathbb{Z}/12 \to 0$ cho ta $\mathbb{Z}/12$ từ hai bản sao của $\mathbb{Z}$. Vậy nếu một tính chất đúng với $\mathbb{Z}$, và nếu nó truyền từ hai thành viên của một dãy khớp ngắn sang thành viên thứ ba, thì nó đúng với mọi nhóm abel hữu hạn sinh. Đó là các bó mạch lạc trên $\operatorname{Spec}\mathbb{Z}$.

Cách làm này dùng được trên mỗi lược đồ Noether. Phương pháp này là **phép tháo gỡ bó mạch lạc** (tiếng Pháp là dévissage, nghĩa là tháo ốc vít): ta tháo một bó ra cho đến khi chỉ còn lại các mảnh đơn giản.

::: lemma lem:sfin-devissage (Phép tháo gỡ) {lean="none: phát biểu dùng các bó mạch lạc trên các lược đồ, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ Noether và $\mathcal{C}$ là một lớp các bó mạch lạc trên $X$, đóng với các đẳng cấu. Giả sử:

- (a) Bó $0$ thuộc $\mathcal{C}$. Nếu hai trong ba bó của một dãy khớp $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ các bó mạch lạc thuộc $\mathcal{C}$ thì bó thứ ba cũng thuộc $\mathcal{C}$.
- (b) Với mỗi lược đồ con đóng nguyên $Z$ của $X$ có điểm tổng quát $\eta$, một bó $\mathcal{G}$ nào đó trong $\mathcal{C}$ có các tính chất sau: $\operatorname{Supp}\mathcal{G} \subseteq Z$, thớ $\mathcal{G}_\eta$ bị iđêan cực đại của $\mathcal{O}_{X, \eta}$ triệt tiêu, và $\dim_{\kappa(\eta)}\mathcal{G}_\eta = 1$.

Khi đó $\mathcal{C}$ chứa mọi bó mạch lạc trên $X$.
:::

Chẳng hạn, điều kiện (b) đúng nếu $\mathcal{G}$ là một $\mathcal{O}_Z$-môđun có hạng $1$ tại điểm tổng quát của $Z$.

::: proof
Giả sử có một bó mạch lạc không thuộc $\mathcal{C}$. Không gian $X$ là Noether. Vậy trong các giá của những bó như thế có một tập đóng tối tiểu $W$. Tập này khác rỗng, vì $0 \in \mathcal{C}$. Khi đó mỗi bó mạch lạc có giá là tập con của một tập con đóng nhỏ hơn của $W$ đều thuộc $\mathcal{C}$. Cho $\mathcal{F} \notin \mathcal{C}$ là một bó có giá $W$.

*Tập $W$ với cấu trúc rút gọn của nó.* Gọi $\mathcal{I}$ là bó iđêan của lược đồ con rút gọn $W$. Trên một tập mở afin, $\mathcal{F}$ bị một lũy thừa của $\mathcal{I}$ triệt tiêu, vì $\mathcal{F}$ được cho bởi một môđun hữu hạn trên một vành Noether. Vậy $\mathcal{I}^N\mathcal{F} = 0$ với một $N$ nào đó. Nếu mọi tầng $\mathcal{I}^j\mathcal{F}/\mathcal{I}^{j+1}\mathcal{F}$ đều thuộc $\mathcal{C}$ thì $\mathcal{F}$ cũng thuộc $\mathcal{C}$, theo (a). Vậy có một tầng không thuộc $\mathcal{C}$. Giá của tầng này là tập con của $W$, nên nó bằng $W$. Ta thay $\mathcal{F}$ bằng tầng này. Bây giờ $\mathcal{I}\mathcal{F} = 0$.

*Tập $W$ là bất khả quy.* Giả sử $W = W_1 \cup W_2$ với các tập đóng nhỏ hơn, và gọi $\mathcal{I}_1, \mathcal{I}_2$ là các bó iđêan rút gọn của chúng. Khi đó $\mathcal{F}$ bị $\mathcal{I}_1\mathcal{I}_2 \subseteq \mathcal{I}$ triệt tiêu. Trong dãy $0 \to \mathcal{I}_1\mathcal{F} \to \mathcal{F} \to \mathcal{F}/\mathcal{I}_1\mathcal{F} \to 0$, bó thứ nhất có giá trong $W_2$ và bó cuối cùng có giá trong $W_1$. Vậy cả hai bó này đều thuộc $\mathcal{C}$, và $\mathcal{F} \in \mathcal{C}$. Đây là một mâu thuẫn. Vậy $W$ là một lược đồ con đóng nguyên $Z$. Gọi $\eta$ là điểm tổng quát của nó, và đặt $r = \dim_{\kappa(\eta)}\mathcal{F}_\eta$.

*So sánh với $\mathcal{G}$.* Lấy $\mathcal{G}$ từ (b) ứng với $Z$. Cả $\mathcal{G}_\eta^r$ và $\mathcal{F}_\eta$ đều là các không gian vectơ có số chiều $r$ trên $\kappa(\eta)$, nên có một đẳng cấu $\theta$ các $\mathcal{O}_{X,\eta}$-môđun giữa chúng. Vì cả hai bó đều mạch lạc, $\theta$ là thớ của một đẳng cấu $\mathcal{G}^r|_V \cong \mathcal{F}|_V$ trên một lân cận mở $V$ của $\eta$. Đồ thị của đẳng cấu này là một môđun con mạch lạc của $(\mathcal{G}^r \oplus \mathcal{F})|_V$. Theo @prop:qcoh-extend-coherent, có một bó mạch lạc $\mathcal{H} \subseteq \mathcal{G}^r \oplus \mathcal{F}$ sao cho $\mathcal{H}|_V$ bằng đồ thị đó. Vậy hai phép chiếu
$$ p : \mathcal{H} \to \mathcal{G}^r , \qquad q : \mathcal{H} \to \mathcal{F} $$
là các đẳng cấu trên $V$. Hạt nhân và đối hạt nhân của chúng có giá trong $Z \setminus V$, một tập đóng nhỏ hơn. Vậy các hạt nhân và đối hạt nhân này thuộc $\mathcal{C}$. Theo (a), bó $\mathcal{G}^r$ thuộc $\mathcal{C}$, rồi ảnh của $p$ cũng vậy, và rồi $\mathcal{H}$ cũng vậy. Theo (a) đối với $q$, ảnh của $q$ thuộc $\mathcal{C}$, và rồi $\mathcal{F}$ cũng vậy. Đây là một mâu thuẫn.
:::

## Tính hữu hạn đối với các cấu xạ riêng

::: theorem thm:sfin-proper (Tính hữu hạn đối với các cấu xạ riêng) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó mạch lạc, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, $f : X \to Y$ là một cấu xạ riêng, và $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Bó $R^if_\ast\mathcal{F}$ là mạch lạc với mọi $i \geq 0$.
2. Nếu $Y = \operatorname{Spec} A$ thì $H^i(X, \mathcal{F})$ là một $A$-môđun hữu hạn sinh với mọi $i \geq 0$, và bằng $0$ với mọi $i$ đủ lớn.
:::

Dàn ý của chứng minh có bốn bước:

- quy về trường hợp $Y = \operatorname{Spec} A$ và các môđun $H^i(X, \mathcal{F})$;
- các bó có đối đồng điều hữu hạn lập thành một lớp có tính chất (a) của phép tháo gỡ;
- với một lược đồ nguyên $Z$, bổ đề Chow cho ta một lược đồ xạ ảnh $Z'$ trên $Z$ (@fig:sfin-chow);
- ảnh trực tiếp của một phép xoắn bậc cao trên $Z'$ chính là bó $\mathcal{G}$ mà (b) đòi hỏi.

::: figure fig:sfin-chow {fig=g14-sfin-chow width=0.8}
Bổ đề Chow cho một lược đồ nguyên $Z$ riêng trên $Y$. Lược đồ $Z'$ là xạ ảnh trên $Y$, và $\pi$ là một đẳng cấu trên tập mở $U$. Bên ngoài $U$ là tập đóng $B$.
:::

::: proof
*Quy về trường hợp afin.* Cho $V = \operatorname{Spec} A$ là một tập mở afin của $Y$. Theo @thm:cech-direct-image, bó $R^if_\ast\mathcal{F}$ là tựa mạch lạc, và các lát cắt của nó trên $V$ là $H^i(f^{-1}(V), \mathcal{F})$. Vậy phần 1 suy ra từ phần 2 cho $f^{-1}(V) \to V$. Đặt $Y = \operatorname{Spec} A$ với $A$ là Noether. Lược đồ $X$ là tách và có một phủ gồm hữu hạn tập mở afin. Vậy $H^i(X, \mathcal{F}) = 0$ với $i$ đủ lớn, theo @cor:cech-bound.

*Lớp các bó.* Gọi $\mathcal{C}$ là lớp các bó mạch lạc trên $X$ mà mọi $H^i(X, \mathcal{F})$ đều là các $A$-môđun hữu hạn. Lớp này chứa $0$. Trong dãy khớp dài của $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$, mỗi nhóm đứng giữa một nhóm của mỗi bó trong hai bó còn lại. Nếu hai nhóm bên cạnh là hữu hạn sinh thì nhóm này là hữu hạn sinh, vì $A$ là Noether. Vậy (a) đúng.

*Bổ đề Chow.* Cho $v : Z \to X$ là một lược đồ con đóng nguyên. Lược đồ $Z$ là riêng trên $A$. Theo @exr:prj-chow, có một lược đồ nguyên $Z'$ xạ ảnh trên $A$, một cấu xạ toàn ánh $\pi : Z' \to Z$ trên $A$, và một tập mở khác rỗng $U \subseteq Z$ với $\pi^{-1}(U) \cong U$. Cho $w : Z' \to \mathbb{P}^N_A$ là một phép nhúng đóng trên $A$, và đặt $\mathcal{L} = w^\ast\mathcal{O}(1)$.

Ta chỉ ra rằng $\pi$ thỏa mãn các giả thiết của @cor:sfin-direct-image với cùng bó $\mathcal{L}$ đó. Cấu xạ $(w, \pi) : Z' \to \mathbb{P}^N_A \times_A Z = \mathbb{P}^N_Z$ là hợp của đồ thị $Z' \to Z' \times_A Z$ của $\pi$ và phép đổi cơ sở $Z' \times_A Z \to \mathbb{P}^N_A \times_A Z$ của $w$. Đồ thị này là một phép nhúng đóng, vì $Z$ là tách trên $A$ (@prop:vlc-graph). Vậy $(w, \pi)$ là một phép nhúng đóng. Kéo lùi của $\mathcal{O}(1)$ qua phép nhúng này là $\mathcal{L}$, và phép chiếu của nó xuống $Z$ là $\pi$.

*Bó $\mathcal{G}$.* Theo @cor:sfin-direct-image, có một $m$ sao cho $\pi_\ast\mathcal{L}^m$ là mạch lạc và $R^i\pi_\ast\mathcal{L}^m = 0$ với mọi $i > 0$. Đặt $\mathcal{G} = v_\ast\pi_\ast\mathcal{L}^m$. Đây là một $\mathcal{O}_Z$-môđun. Trên $U$, bó này đẳng cấu với bó khả nghịch $\mathcal{L}^m|_{\pi^{-1}(U)}$, nên nó có hạng $1$ tại điểm tổng quát của $Z$. Theo @cor:shfc-leray, trước hết cho $v$ rồi cho $\pi$, ta có
$$ H^i(X, \mathcal{G}) \cong H^i(Z, \pi_\ast\mathcal{L}^m) \cong H^i(Z', \mathcal{L}^m) . $$ {#eq:sfin-chow}
Các đẳng cấu này là tuyến tính trên $A$. Môđun cuối cùng là hữu hạn theo @thm:sfin-serre, vì $Z'$ là một lược đồ con đóng của $\mathbb{P}^N_A$. Vậy $\mathcal{G} \in \mathcal{C}$, và (b) đúng. Theo @lem:sfin-devissage, $\mathcal{C}$ chứa mọi bó mạch lạc trên $X$.
:::

Ở đây ta không thể dùng $\mathcal{G} = \mathcal{O}_Z$. Ta không biết gì về đối đồng điều của bó này trước khi chứng minh kết thúc. Bổ đề cho phép ta chọn, với mỗi $Z$, một bó dễ tính.

Mục này không có định lý triệt tiêu nào. Trên một lược đồ riêng có thể không có bó dồi dào nào, và khi đó không có phép xoắn nào làm mất đối đồng điều bậc cao của mọi bó mạch lạc (@thm:sfin-ample).

## Các hàm toàn cục

Cho $k$ là một trường và $X$ là riêng trên $k$. Theo định lý, mọi không gian $H^i(X, \mathcal{F})$ của một bó mạch lạc đều có số chiều hữu hạn. Với $i = 0$ và $\mathcal{F} = \mathcal{O}_X$, đây là một phát biểu về các hàm.

::: corollary cor:sfin-functions (Các hàm trên một lược đồ riêng) {lean="none: chứng minh dùng định lý hữu hạn cho các cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ riêng trên một trường $k$. Khi đó $H^0(X, \mathcal{O}_X)$ là một $k$-đại số có số chiều hữu hạn. Nếu $X$ là nguyên thì đại số này là một trường, và trường đó là một mở rộng hữu hạn của $k$. Nếu hơn nữa $k$ là đóng đại số thì $H^0(X, \mathcal{O}_X) = k$.
:::

::: proof
Phát biểu thứ nhất là phần 2 của @thm:sfin-proper. Nếu $X$ là nguyên thì $H^0(X, \mathcal{O}_X)$ là một miền nguyên có số chiều hữu hạn trên $k$. Phép nhân với một phần tử khác không là đơn ánh, nên nó là toàn ánh. Do đó mỗi phần tử khác không có một nghịch đảo. Một trường đóng đại số không có mở rộng hữu hạn nào lớn hơn nó.
:::

Trong @prop:vlc-constants, ta đã có $H^0 = k$ với $X$ liên thông hình học và rút gọn hình học. Hệ quả này cho biết những gì còn lại khi không có các giả thiết đó. Đối với $X = \mathbb{P}^1_{\mathbb{C}}$ trên $\mathbb{R}$, trường này là $\mathbb{C}$, có số chiều $2$. Đối với điểm kép $X = \operatorname{Spec} k[t]/(t^2)$, đại số này không phải là một trường. Đối với $r$ bản sao rời nhau của $\mathbb{P}^1_k$, đại số này là $k^r$.

::: check chk:sfin-proper

1. Cho $X$ là một lược đồ Noether, và giả sử $\mathcal{C}$ thỏa mãn (a). Giả sử $\mathcal{O}_Z \in \mathcal{C}$ với mỗi lược đồ con đóng nguyên $Z$. Vì sao $\mathcal{C}$ chứa mọi bó mạch lạc?
2. Gọi $\mathcal{C}$ là lớp các bó mạch lạc $\mathcal{F}$ trên $\mathbb{P}^1_k$ có $h^0(\mathcal{F}) = h^1(\mathcal{F})$. Chỉ ra rằng $\mathcal{C}$ thỏa mãn (a). Với những lược đồ con đóng nguyên $Z$ nào thì (b) không đúng?
3. Bước nào của chứng minh @thm:sfin-proper không dùng được cho $X = \mathbb{A}^1_k$ trên $Y = \operatorname{Spec} k$?
:::
