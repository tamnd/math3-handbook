---
title: "Các nhóm có hạng"
source: content/F8-model-theory/10-morley-rank/08-morr-groups.md
source_hash: "e97dd101"
translator: agent
reviewed_by: ""
---

Một nhóm con $H$ của $K$ chia $K$ thành các lớp kề, và mọi lớp kề đều trông giống như $H$. Mục này rút ra ba hệ quả cho các nhóm có hạng: các dãy giảm phải dừng, có một nhóm con định nghĩa được nhỏ nhất có chỉ số hữu hạn, và nhóm con này có bậc $1$.

Một nhóm *định nghĩa được* trong $\mathfrak{M}$ là một tập định nghĩa được $G \subseteq M^n$ cùng với một phép nhân định nghĩa được. Khi đó phép lấy nghịch đảo cũng định nghĩa được. Các ví dụ là nhóm cộng và nhóm nhân của một trường, và các nhóm ma trận trên trường ấy. Theo @thm:morr-totally-transcendental, mọi tập định nghĩa được trong một mô hình của một lý thuyết ω-ổn định đều có hạng. Ta lấy các hạng và bậc trong một mở rộng sơ cấp $\aleph_0$-bão hòa.

## Các dãy giảm

::: theorem thm:morr-chains (Các dãy nhóm con định nghĩa được)
Cho $G$ là một nhóm định nghĩa được trong một mô hình của một lý thuyết ω-ổn định.

1. Cho $H \subsetneq K$ là hai nhóm con định nghĩa được của $G$. Nếu chỉ số của $H$ trong $K$ là vô hạn, thì $\operatorname{MR}(H) < \operatorname{MR}(K)$. Nếu chỉ số này là một số hữu hạn $m$, thì $\operatorname{MR}(H) = \operatorname{MR}(K)$ và $\operatorname{MD}(K) = m \operatorname{MD}(H)$.
2. Không có dãy vô hạn $H_0 \supsetneq H_1 \supsetneq H_2 \supsetneq \cdots$ nào gồm các nhóm con định nghĩa được.
3. Giao của một họ nhóm con định nghĩa được bất kỳ là giao của hữu hạn nhóm con trong họ, nên giao ấy định nghĩa được.
4. Mỗi đồng cấu đơn ánh định nghĩa được $f \colon G \to G$ đều là toàn ánh.
:::

::: proof
*Phần 1.* Ánh xạ $x \mapsto gx$ là một song ánh định nghĩa được từ $H$ tới $gH$. Vậy mọi lớp kề có cùng hạng $\alpha$ và cùng bậc với $H$. Nếu có vô hạn lớp kề, thì $\operatorname{MR}(K) \geq \alpha + 1$. Nếu có $m$ lớp kề, thì $K$ là hợp rời của $m$ tập có hạng $\alpha$ và bậc $\operatorname{MD}(H)$, và các quy tắc của Mục 10.3 áp dụng được.

*Phần 2.* Theo phần 1, mỗi bước làm giảm hạng, hoặc giữ nguyên hạng và làm giảm bậc. Hạng chỉ có thể giảm hữu hạn lần, vì không có dãy giảm vô hạn các số thứ tự. Sau lần giảm hạng cuối cùng, bậc chỉ giảm hữu hạn lần.

*Phần 3.* Nếu không có họ con hữu hạn nào có cùng giao với cả họ, thì ta chọn được $H_1, H_2, \dots$ trong họ sao cho $H_1 \cap \dots \cap H_{k+1}$ là một nhóm con thực sự của $H_1 \cap \dots \cap H_k$ với mỗi $k$. Điều này mâu thuẫn với phần 2.

*Phần 4.* Nhóm con $f(G)$ có cùng hạng và cùng bậc với $G$, vì $f$ là một song ánh định nghĩa được từ $G$ lên nhóm con này. Theo phần 1, nó không phải là một nhóm con thực sự.
:::

@fig:morr-groups cho thấy một dãy giảm phải dừng. Theo phần 4, nhóm $(\mathbb{Z}, +)$ không ω-ổn định, vì $x \mapsto 2x$ là đơn ánh mà không phải là toàn ánh.

::: figure fig:morr-groups {fig=f8-morr-groups width=0.8}
Dãy $\mathbb{C}^* \times \mathbb{C}^* \supsetneq \mathbb{C}^* \times \mu_6 \supsetneq \mathbb{C}^* \times \mu_3 \supsetneq \mathbb{C}^* \times 1 \supsetneq 1 \times 1$ với các cặp hạng và bậc. Mỗi bước làm giảm hạng, hoặc giữ nguyên hạng và làm giảm bậc. Diện tích trong hình không có ý nghĩa.
:::

## Thành phần liên thông

::: definition def:morr-connected (Thành phần liên thông)
Cho $G$ là một nhóm định nghĩa được trong một mô hình của một lý thuyết ω-ổn định. **Thành phần liên thông của một nhóm định nghĩa được** $G$ là giao $G^\circ$ của tất cả các nhóm con định nghĩa được có chỉ số hữu hạn trong $G$. Nhóm $G$ là *liên thông* nếu $G = G^\circ$.
:::

Theo phần 3 của @thm:morr-chains, $G^\circ$ là giao của hữu hạn nhóm con có chỉ số hữu hạn. Vậy $G^\circ$ định nghĩa được và có chỉ số hữu hạn, và đó là nhóm con định nghĩa được nhỏ nhất có chỉ số hữu hạn. Một tự đẳng cấu định nghĩa được của $G$ hoán vị các nhóm con định nghĩa được có chỉ số hữu hạn, nên nó đưa $G^\circ$ tới chính $G^\circ$. Nói riêng, $G^\circ$ là một nhóm con chuẩn tắc. Công thức của $G^\circ$ cũng định nghĩa thành phần liên thông trong mỗi mở rộng sơ cấp $\mathfrak{N}$. Nếu một công thức $\psi(x, b)$ với $b$ trong $N$ định nghĩa một nhóm con có chỉ số $m$ không chứa thành phần này, thì một $b'$ nào đó trong $M$ cũng sẽ làm như vậy trong $\mathfrak{M}$.

::: corollary cor:morr-finite-kernel (Hạt nhân hữu hạn)
Cho $G$ là một nhóm liên thông, và cho $f \colon G \to G$ là một đồng cấu định nghĩa được có hạt nhân hữu hạn. Khi đó $f$ là toàn ánh.
:::

::: proof
Các thớ của $f$ là các lớp kề của hạt nhân. Vậy $\operatorname{MR}(f(G)) = \operatorname{MR}(G)$ theo @prop:morr-rank-rules. Theo phần 1 của @thm:morr-chains, chỉ số của $f(G)$ trong $G$ là hữu hạn, nên $f(G) = G$.
:::

::: example ex:morr-components (Hai nhóm)

1. *$\mathbb{C}^* \times \mu_3$.* Trong trường $\mathbb{C}$, đặt $G = \mathbb{C}^* \times \mu_3$, với $\mu_3$ là nhóm các căn bậc ba của đơn vị. Một nhóm con định nghĩa được có chỉ số hữu hạn trong $\mathbb{C}^*$ là vô hạn, nên nó có phần bù hữu hạn, và hai lớp kề khác nhau của nó sẽ có điểm chung. Vậy $\mathbb{C}^*$ là liên thông. Nhóm con $H = \mathbb{C}^* \times \{1\}$ có chỉ số $3$. Một nhóm con định nghĩa được có chỉ số hữu hạn trong $G$ có giao với $H$ là một nhóm con có chỉ số hữu hạn của $H$, nên nó chứa $H$. Vậy $G^\circ = H$. Hạng của $G$ là $1$ và bậc của $G$ là $3$, tức là số các lớp kề.
2. *$G = (\mathbb{Z}/4)^{(\omega)}$,* nhóm các dãy trong $\mathbb{Z}/4$ có hữu hạn thành phần khác không, trong ngôn ngữ của các nhóm. Cho $G_2$ là nhóm con gồm các phần tử $x$ với $2x = 0$. Khi đó $G_2 = 2G$, và $x \mapsto 2x$ cho $G/G_2 \cong G_2$.

   Cho $\mathfrak{N}$ là một mở rộng sơ cấp. Trong $\mathfrak{N}$ ta có $4x = 0$, và $2x = 0$ chỉ với $x \in 2N$. Nâng một cơ sở của $N / 2N$ trên $\mathbb{F}_2$ lên $N$. Hệ được nâng lên là một cơ sở của $N$ xem như một môđun trên $\mathbb{Z}/4$, nên mỗi phần tử ngoài $2N$ thuộc một cơ sở. Cho $A \subseteq N$ là một tập hữu hạn. Khi đó $N = W \oplus W'$, với $A \subseteq W$, $W$ hữu hạn và cả hai phần đều tự do. Cho $c = w + u$ và $c' = w' + u'$ với $w, w' \in W$ và $u, u' \in W'$.

   *Ngoài hữu hạn lớp kề.* Giả sử $u, u' \notin 2W'$. Lấy hai cơ sở của $W'$ lần lượt chứa $u$ và $u'$. Có một tự đẳng cấu là ánh xạ đồng nhất trên $W$, đưa $u$ tới $u' + w' - w$ và đưa các phần tử khác của cơ sở thứ nhất tới các phần tử khác của cơ sở thứ hai. Tự đẳng cấu này đưa $c$ tới $c'$. Vậy mọi phần tử ngoài hợp hữu hạn $W + G_2$ của các lớp kề có cùng một kiểu trên $A$.

   *Trong $G_2$.* Cho $c, c' \in G_2 \setminus W$. Khi đó $u = 2v$ và $u' = 2v'$ khác $0$, và $w' - w \in W \cap G_2 = 2W$, nên ta viết $w' - w = 2t$ với một $t \in W$. Như trên, có một tự đẳng cấu là ánh xạ đồng nhất trên $W$ và đưa $v$ tới $v' + t$. Tự đẳng cấu này đưa $c$ tới $c'$. Vậy một tập con định nghĩa được của $G_2$ hữu hạn hoặc có phần bù hữu hạn trong $G_2$, trong mỗi $\mathfrak{N}$. Vậy $G_2$ là cực tiểu mạnh, và mỗi lớp kề cũng có hạng $1$.

   *Kết quả.* Có vô hạn lớp kề của $G_2$, nên $\operatorname{MR}(G) \geq 2$. Trong hai tập định nghĩa được rời nhau, có một tập là tập con của một hợp hữu hạn các lớp kề, nên hạng của tập này không vượt quá $1$. Vậy $\operatorname{MR}(G) = 2$ và $\operatorname{MD}(G) = 1$. Một tập đếm được là tập con của một mô hình đếm được $W$, và một cơ sở của $W$ là một phần của một cơ sở của mỗi mở rộng sơ cấp. Chính các tự đẳng cấu ấy cho thấy $S_1(W)$ đếm được: có một kiểu với mỗi $w \in W$, một kiểu với mỗi lớp kề $w + G_2$, và một kiểu nữa. Vậy $G$ là ω-ổn định, và theo phần 1 của @thm:morr-chains, nó liên thông.
:::

## Các kiểu trên một mô hình là định nghĩa được

Một nhóm liên thông có bậc $1$. Trong chứng minh, ta cho nhóm tác động lên các kiểu, và ta cần một bổ đề về các kiểu trên một mô hình.

::: lemma lem:morr-type-definable (Các kiểu là định nghĩa được)
Cho $\mathfrak{M}$ là một mô hình của một lý thuyết ω-ổn định, cho $p \in S_n(M)$, và cho $\varphi(x, y)$ là một $\mathcal{L}$-công thức. Khi đó tập $\{b : \varphi(x, b) \in p\}$ định nghĩa được trong $\mathfrak{M}$.
:::

::: proof
Ta viết $\varphi^0$ cho $\varphi$ và $\varphi^1$ cho $\neg \varphi$. Cho $\theta(x)$ là một công thức trên $M$. Ta nói rằng $\theta$ *có một cây có chiều cao $h$* nếu có các bộ $b_s$ trong $M$, với $s$ là các xâu nhị phân có độ dài nhỏ hơn $h$, có tính chất sau. Với mỗi xâu nhị phân $t = t_0 t_1 \cdots t_{h-1}$, công thức
$$ \theta(x) \wedge \bigwedge_{i < h} \varphi^{t_i}(x, b_{t_0 \cdots t_{i-1}}) $$
có nghiệm. Đây là một điều kiện bậc nhất về các tham số của $\theta$. Chiều cao $0$ có nghĩa là $\theta$ có nghiệm.

*Các chiều cao bị chặn.* Giả sử công thức $x = x$ có một cây với mỗi chiều cao. Theo tính compact (@thm:lsk-compactness), có một mở rộng sơ cấp chứa các bộ $b_s$ với mọi xâu nhị phân hữu hạn $s$ sao cho điều kiện đúng với mỗi $h$. Cho $A$ là tập đếm được gồm các thành phần của chúng. Với mỗi dãy nhị phân vô hạn $f$, các công thức dọc theo $f$ tạo thành một kiểu bộ phận trên $A$. Hai dãy khác nhau cho hai công thức mâu thuẫn với nhau tại vị trí đầu tiên mà chúng khác nhau. Vậy $S_n(A)$ có ít nhất $2^{\aleph_0}$ phần tử, trái với @lem:morr-stable-tuples.

Vậy mỗi $\theta \in p$ có một chiều cao lớn nhất $R(\theta)$. Chọn $\theta \in p$ sao cho $h = R(\theta)$ nhỏ nhất có thể. Ta khẳng định rằng
$$ \varphi(x, b) \in p \iff \theta \wedge \varphi(x, b) \text{ có một cây có chiều cao } h . $$
Vế phải là một công thức theo $b$ với các tham số của $\theta$, nên khẳng định này chứng minh bổ đề. Nếu $\varphi(x, b) \in p$, thì $\theta \wedge \varphi(x, b)$ thuộc $p$, nên $R(\theta \wedge \varphi(x, b)) \geq h$. Nếu $\varphi(x, b) \notin p$, thì $\theta \wedge \neg \varphi(x, b)$ thuộc $p$ và có một cây có chiều cao $h$. Nếu $\theta \wedge \varphi(x, b)$ cũng có một cây như vậy, thì hai cây này cùng với $b$ ở gốc sẽ tạo thành một cây có chiều cao $h + 1$ cho $\theta$, vô lý.
:::

::: proposition prop:morr-connected-degree (Các nhóm liên thông có bậc 1)
Cho $G$ là một nhóm liên thông định nghĩa được trong một mô hình của một lý thuyết ω-ổn định. Khi đó $\operatorname{MD}(G) = 1$. Vậy với mỗi nhóm định nghĩa được $G$, bậc $\operatorname{MD}(G)$ bằng $\operatorname{MD}(G^\circ)$ nhân với chỉ số của $G^\circ$, tức là bằng chỉ số này.
:::

::: proof
Ta có thể lấy mô hình $\mathfrak{M}$ là $\aleph_0$-bão hòa. Đặt $\alpha = \operatorname{MR}(G)$. Theo phần 3 của @prop:morr-type-formula, có hữu hạn kiểu trong $S_n(M)$ chứa công thức của $G$ và có hạng $\alpha$, và số các kiểu ấy là $\operatorname{MD}(G)$.

*Nhóm giữ cố định các kiểu này.* Với $g \in G$ và một kiểu $p$ như vậy, cho $gp$ là tập các công thức $\psi(x)$ với $\psi(gx) \in p$. Nếu $a$ thực hiện $p$, thì $ga$ thực hiện $gp$. Ánh xạ $x \mapsto gx$ là một song ánh định nghĩa được của $G$, nên $gp$ lại là một trong các kiểu này. Vậy $G$ tác động lên một tập hữu hạn, và nhóm con ổn định (stabilizer) $\operatorname{Stab}(p) = \{g : gp = p\}$ có chỉ số hữu hạn trong $G$. Với một $\mathcal{L}$-công thức $\varphi(x, y)$, đặt
$$ S_\varphi = \{g \in G : \varphi(hx, b) \in p \iff \varphi(hgx, b) \in p \text{ với mọi } h \in G \text{ và mọi } b\} . $$
Theo @lem:morr-type-definable, áp dụng cho công thức $\varphi(zx, y)$ với các tham số $(z, y)$, tập $S_\varphi$ định nghĩa được. Đây là một nhóm con: với một tích $gg'$, dùng điều kiện của $g'$ tại $hg$, và với $g^{-1}$, dùng điều kiện của $g$ tại $hg^{-1}$. Giao của tất cả các $S_\varphi$ là $\operatorname{Stab}(p)$. Theo phần 3 của @thm:morr-chains, $\operatorname{Stab}(p)$ định nghĩa được. Vì $G$ liên thông, $\operatorname{Stab}(p) = G$. Tương tự, $pg = p$ với mọi $g \in G$, trong đó $\psi(x) \in pg$ khi và chỉ khi $\psi(xg) \in p$.

*Một thứ tự.* Giả sử có hai kiểu như vậy với $p \neq q$. Cho $X \subseteq G$ là một tập định nghĩa được trên $M$ có công thức thuộc $p$ mà không thuộc $q$. Ta lần lượt chọn $a_0, b_0, a_1, b_1, \dots$ trong $G$ sao cho
$$ b_j a_i \in X \iff j < i . $$
Giả sử đã có $b_0, \dots, b_{i-1}$. Vì $b_j p = p$, công thức $b_j x \in X$ thuộc $p$ với mỗi $j < i$. Hội của các công thức này có một nghiệm $a_i$ trong $G$. Tiếp theo, giả sử đã có $a_0, \dots, a_j$. Vì $q a_i = q$, công thức $x a_i \in X$ không thuộc $q$ với $i \leq j$. Vậy hội của các công thức $x a_i \notin X$ thuộc $q$, và hội này có một nghiệm $b_j$.

*Quá nhiều kiểu.* Theo tính compact, có một mở rộng sơ cấp chứa các phần tử $a_r, b_r$ với $r \in \mathbb{Q}$ sao cho $b_s a_r \in X$ khi và chỉ khi $s < r$. Cho $A$ gồm tất cả các $b_s$ và các tham số của $X$. Với mỗi số thực $t \notin \mathbb{Q}$, các công thức $b_s x \in X$ với $s < t$ và $b_s x \notin X$ với $s > t$ tạo thành một kiểu bộ phận: hữu hạn công thức trong số đó được thỏa mãn bởi $a_r$ với một số hữu tỉ $r$ đủ gần $t$. Với $t < t'$, có một số hữu tỉ $s$ nằm giữa chúng, và hai kiểu khác nhau ở công thức $b_s x \in X$. Vậy có $2^{\aleph_0}$ kiểu trên tập đếm được $A$, vô lý. Vậy $\operatorname{MD}(G) = 1$. Khẳng định cuối suy ra từ phần 1 của @thm:morr-chains.
:::

Chương 12 chỉ ra rằng một lý thuyết ổn định không có công thức nào sắp thứ tự một dãy vô hạn theo cách này.

::: check chk:morr-groups

1. Cho $V$ là một không gian vectơ vô hạn trên $\mathbb{F}_2$, trong ngôn ngữ của các nhóm. Chỉ ra rằng $V$ liên thông, mặc dù nó có nhiều nhóm con có chỉ số $2$.
2. Tìm $G^\circ$, hạng và bậc của $G = \{(x, y) \in \mathbb{C}^* \times \mathbb{C}^* : x^2 = y^2\}$.
3. Chứng minh của @prop:morr-connected-degree dùng ở đâu việc cả các phép tịnh tiến trái lẫn các phép tịnh tiến phải đều giữ cố định các kiểu?
:::
