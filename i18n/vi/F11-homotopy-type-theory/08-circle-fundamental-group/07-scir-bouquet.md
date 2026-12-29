---
title: "Một bó đường tròn"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/07-scir-bouquet.md
source_hash: "d66c6705"
translator: agent
reviewed_by: ""
---

Đường tròn là một điểm với một vòng. Một bó đường tròn là một điểm với một vòng cho mỗi phần tử của một kiểu $A$. Với $A := \mathbf{2}$, đó là hình số tám của @fig:scir-two-circles. Các vòng của nó là các từ theo các vòng đã cho và nghịch đảo của chúng, và hai từ cho cùng một vòng khi và chỉ khi chúng có cùng dạng rút gọn. Ta chứng minh điều này bằng một họ mã có thớ là tập hợp các từ rút gọn, theo cùng cách như với đường tròn. Để rút gọn các từ, ta cần đẳng thức quyết định được trên $A$.

::: figure fig:scir-two-circles {fig=f11-scir-two-circles width=0.7}
Bó đường tròn $W_{\mathbf{2}}$, hình số tám. Nó có một điểm $\mathrm{pt}$ và hai vòng $\ell_a$ và $\ell_b$. Các vòng $\ell_a \bullet \ell_b$ và $\ell_b \bullet \ell_a$ đi quanh cả hai đường tròn theo các thứ tự khác nhau, và chúng không bằng nhau.
:::

## Các từ và bó đường tròn

Cho $A : \mathcal{U}_i$ có đẳng thức quyết định được, và cho $!_A : A \to \mathbf{1}$ là ánh xạ duy nhất. Bó đường tròn trên $A$ là
$$ W_A := \mathrm{coeq}(!_A, !_A), \qquad \mathrm{pt} := \iota(\star), \qquad \ell_a := \kappa(a) : \mathrm{pt} = \mathrm{pt} \ \text{ với } a : A . $$
Các chữ cái là các phần tử của $A \times \mathbf{2}$. Ta viết $a^{+}$ cho $(a, 1_{\mathbf{2}})$ và $a^{-}$ cho $(a, 0_{\mathbf{2}})$. Chữ cái đối $\bar{x}$ của một chữ cái $x$ có dấu ngược lại. Ta đặt $\ell_{a^{+}} := \ell_a$ và $\ell_{a^{-}} := \ell_a^{-1}$. Vậy $\ell_{\bar{x}} \bullet \ell_x = \mathrm{refl}$ với mỗi chữ cái $x$.

Một từ có độ dài $n$ là một phần tử của $(A \times \mathbf{2})^n$, trong đó $X^0 := \mathbf{1}$ và $X^{n+1} := X^n \times X$ bằng đệ quy vào vũ trụ. Kiểu các từ là $\sum_{n : \mathbb{N}} (A \times \mathbf{2})^n$. Ta viết một từ là $x_1 \cdots x_n$, và viết $w x$ cho từ $w$ được nối tiếp bởi chữ cái $x$. Một từ là rút gọn nếu không có chữ cái nào đứng cạnh chữ cái đối của nó. Điều kiện này là một tích của các phủ định của các kiểu đường, nên nó là một mệnh đề. Gọi $\mathrm{Red}(A)$ là kiểu các từ rút gọn. Các từ có đẳng thức quyết định được theo @lem:ntyp-decidable-closure và quy nạp theo $n$, nên chúng tạo thành một tập hợp theo @thm:ntyp-hedberg. Khi đó $\mathrm{Red}(A)$ là một tập hợp theo phần 3 của @thm:ntyp-closure.

Với một chữ cái $x$ và một từ rút gọn $w$, gọi $\sigma_x(w)$ là dạng rút gọn của $w x$:
$$ \sigma_x(\varnothing) := x, \qquad \sigma_x(v y) := \begin{cases} v & \text{nếu } y = \bar{x}, \\ v y x & \text{trong trường hợp còn lại}. \end{cases} $$
Phép thử hỏi có một đường $y = \bar{x}$ hay không. Nó quyết định được, vì các chữ cái có đẳng thức quyết định được. Trong một chứng minh về trường hợp thứ nhất, quy nạp đường theo $y = \bar{x}$ cho phép ta lấy $y \equiv \bar{x}$, và khi đó từ đang xét là $w \equiv v \bar{x}$. Hai phần tử của $\mathrm{Red}(A)$ bằng nhau khi các từ của chúng bằng nhau, vì tính rút gọn là một mệnh đề. Từ rỗng thuộc về trường hợp thứ hai, vì ở đó kết quả cũng là $w x$. Trong cả hai trường hợp, kết quả là một từ rút gọn. Với một từ là biến, hai trường hợp là hai nhánh của một phép xét trường hợp, nên một khẳng định về $\sigma_x(w)$ tách thành chính hai trường hợp đó. Các ánh xạ $\sigma_{a^{+}}$ và $\sigma_{a^{-}}$ là nghịch đảo của nhau. Thật vậy, nếu $w \equiv v a^{-}$ thì $\sigma_{a^{+}}(w) = v$, và $v$ không kết thúc bằng $a^{+}$ vì $w$ là rút gọn, nên $\sigma_{a^{-}}(v) = v a^{-}$. Trong trường hợp còn lại, $\sigma_{a^{+}}(w) = w a^{+}$, và $\sigma_{a^{-}}$ xóa chữ cái cuối cùng. Hợp thành kia là trường hợp đối xứng. Vậy mỗi $\sigma_{a^{+}}$ là một tương đương $\mathrm{Red}(A) \simeq \mathrm{Red}(A)$.

::: example ex:scir-reduce-word (Rút gọn một từ)
Cho $A := \mathbf{2}$ với $a := 0_{\mathbf{2}}$ và $b := 1_{\mathbf{2}}$. Bắt đầu với từ rỗng và lần lượt áp dụng $\sigma$ cho các chữ cái của $a b b^{-1} a^{-1} b$:
$$ \varnothing \ \mapsto \ a \ \mapsto \ a b \ \mapsto \ a \ \mapsto \ \varnothing \ \mapsto \ b . $$
Bước thứ ba triệt tiêu $b$ với $b^{-1}$, và bước thứ tư triệt tiêu $a$ với $a^{-1}$. Vậy dạng rút gọn của $a b b^{-1} a^{-1} b$ là $b$. Định lý dưới đây cho thấy $\ell_a \bullet \ell_b \bullet \ell_b^{-1} \bullet \ell_a^{-1} \bullet \ell_b = \ell_b$ trong $W_{\mathbf{2}}$.
:::

## Các vòng của bó đường tròn

Cho $\mathrm{code} : W_A \to \mathcal{U}_i$ là họ mà @cor:hits-flattening-coequalizer cho với các ánh xạ $!_A, !_A$, với thớ $\mathrm{Red}(A)$ ở phía trên $\star$ và với tương đương $\sigma_{a^{+}}$ cho mỗi $a$. Vậy $\mathrm{code}(\mathrm{pt}) \equiv \mathrm{Red}(A)$, và có một đường $\mathrm{ap}_{\mathrm{code}}(\ell_a) = \mathrm{ua}(\sigma_{a^{+}})$ với mỗi $a$. Cũng như $\tau$ và $\tau'$ trong @eq:scir-tau, có các đường
$$ \tau_x(u) : \mathrm{transport}^{\mathrm{code}}(\ell_x, u) = \sigma_x(u) $$
với mỗi chữ cái $x$ và mỗi $u : \mathrm{Red}(A)$. Với $x \equiv a^{+}$, dùng đường vừa nêu và @lem:uafe-transport-ua. Với $x \equiv a^{-}$, dùng phần 2 của @prop:pths-transport-laws, như trong @eq:scir-tau, với $\sigma_{a^{-}}$ thay cho $\mathrm{pred}$. Ta dùng cùng tên $\mathrm{code}$ như với đường tròn. Với $A := \mathbf{1}$, hai họ trùng nhau qua $S^1 \simeq W_{\mathbf{1}}$, chỉ sai khác tên gọi của các số nguyên.

Giải mã một từ cho một vòng. Bằng đệ quy theo độ dài, đặt $d_0(\varnothing) := \mathrm{refl}$ và $d_0(w x) := d_0(w) \bullet \ell_x$. Vậy $d_0(x_1 \cdots x_n)$ bằng $\ell_{x_1} \bullet \cdots \bullet \ell_{x_n}$, và ta dùng $d_0$ trên các từ rút gọn. Nó thỏa mãn
$$ d_0(\sigma_x(w)) = d_0(w) \bullet \ell_x \qquad \text{với mỗi chữ cái } x \text{ và mỗi } w : \mathrm{Red}(A) . $$ {#eq:scir-decode-step}
Trong trường hợp $w \equiv v \bar{x}$, vế trái là $d_0(v)$ và vế phải là $d_0(v) \bullet \ell_{\bar{x}} \bullet \ell_x = d_0(v)$. Trong trường hợp kia, cả hai vế đều là $d_0(w) \bullet \ell_x$.

Với một từ $v$, gọi $\mathrm{red}(v)$ là dạng rút gọn của nó: $\mathrm{red}(\varnothing) := \varnothing$ và $\mathrm{red}(v x) := \sigma_x(\mathrm{red}(v))$. Với một từ rút gọn $u$, ta có $\mathrm{red}(u) = u$, nhờ quy nạp theo độ dài, vì $\sigma_x(w) = w x$ khi $w x$ là rút gọn.

Kế hoạch chứng minh phần 1 có bốn bước.

1. Định nghĩa $\mathrm{decode}$ bằng phần 2 của @lem:scir-coeq-rules với $d_0$ tại $\mathrm{pt}$, và kiểm tra đường nằm trên $\ell_a$ bằng @eq:scir-decode-step.
2. Kiểm tra (E1): $\mathrm{decode}(\mathrm{pt}, \varnothing)$ là $\mathrm{refl}$.
3. Kiểm tra (E2) tại $\mathrm{pt}$ bằng quy nạp theo độ dài của một từ rút gọn, rồi mở rộng cho $W_A$ vì $\mathrm{code}(x)$ là một tập hợp.
4. Kết luận bằng @lem:pths-encode-decode.

::: theorem thm:scir-bouquet (Các vòng của một bó đường tròn) {lean="none: Lean has no higher inductive types; the free group itself is in def:pres-free-group of Volume A3"}
Cho $A : \mathcal{U}_i$ có đẳng thức quyết định được.

1. Với mỗi $x : W_A$, ánh xạ $\mathrm{encode}(x, -) : (\mathrm{pt} = x) \to \mathrm{code}(x)$ là một tương đương. Tại $\mathrm{pt}$, nó là một tương đương $\Omega(W_A, \mathrm{pt}) \simeq \mathrm{Red}(A)$, với nghịch đảo đưa $x_1 \cdots x_n$ tới $\ell_{x_1} \bullet \cdots \bullet \ell_{x_n}$.
2. Kiểu $W_A$ là một $1$-kiểu, và $\pi_1(W_A, \mathrm{pt}) \simeq \mathrm{Red}(A)$.
3. Tích $u \cdot v := \mathrm{red}(u v)$ làm cho $\mathrm{Red}(A)$ thành một nhóm với đơn vị $\varnothing$. Đó là nhóm tự do $F(A)$ của @def:pres-free-group. Ánh xạ $\lvert p \rvert_0 \mapsto \mathrm{encode}(\mathrm{pt}, p)$ là một đẳng cấu nhóm $\pi_1(W_A, \mathrm{pt}) \cong \mathrm{Red}(A)$.

Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$ và tính ngoại diên của hàm.
:::

::: proof
Hai sự kiện về $W_A$ đóng vai trò của @lem:scir-prop-induction. Cho $P$ là một họ các mệnh đề trên $W_A$. Khi đó một phần tử $b : P(\mathrm{pt})$ cho một lát cắt của $P$, theo phần 2 của @lem:scir-coeq-rules. Giá trị tại $\iota(\star)$ là $b$, và mỗi đường nằm trên $\ell_a$ đều tồn tại vì $P(\mathrm{pt})$ là một mệnh đề. Đặc biệt, $\mathrm{code}(x)$ là một tập hợp với mỗi $x$, vì $\mathrm{isSet}(\mathrm{code}(x))$ là một mệnh đề theo phần 5 của @thm:ntyp-closure và $\mathrm{Red}(A)$ là một tập hợp.

Bước 1. Đặt $R(x) := \mathrm{code}(x) \to (\mathrm{pt} = x)$. Phần 2 của @lem:scir-coeq-rules cần $d_0 : R(\mathrm{pt})$ và, với mỗi $a$, một đường $\mathrm{transport}^R(\ell_a, d_0) = d_0$. Theo @prop:pths-transport-functions và phần 2 của @thm:pths-transport-paths, vế trái bằng $u \mapsto d_0(\mathrm{transport}^{\mathrm{code}}(\ell_a^{-1}, u)) \bullet \ell_a$. Vì $\ell_a^{-1} \equiv \ell_{a^{-}}$, đường $\tau_{a^{-}}(u)$ biến biểu thức này thành $d_0(\sigma_{a^{-}}(u)) \bullet \ell_a$. Theo @eq:scir-decode-step với $x := a^{+}$ và $w := \sigma_{a^{-}}(u)$, nó bằng $d_0(\sigma_{a^{+}}(\sigma_{a^{-}}(u))) = d_0(u)$. Tính ngoại diên của hàm cho đường giữa các hàm, và bổ đề cho $\mathrm{decode}$ với $\mathrm{decode}(\mathrm{pt}, w) \equiv d_0(w)$.

Bước 2. $\mathrm{decode}(\mathrm{pt}, \varnothing) \equiv d_0(\varnothing) \equiv \mathrm{refl}$.

Bước 3. Khẳng định $Q(x) := \prod_{c : \mathrm{code}(x)} \mathrm{encode}(x, \mathrm{decode}(x, c)) = c$ là một mệnh đề với mỗi $x$, theo phần 4 của @thm:ntyp-closure, vì $\mathrm{code}(x)$ là một tập hợp. Vậy chỉ cần chứng minh $Q(\mathrm{pt})$, tức là $\mathrm{transport}^{\mathrm{code}}(d_0(w), \varnothing) = w$ với mỗi từ rút gọn $w$. Ta dùng quy nạp theo độ dài của $w$. Với $w \equiv \varnothing$, cả hai vế đều là $\varnothing$. Với một từ rút gọn $v x$, từ $v$ là rút gọn và không kết thúc bằng $\bar{x}$. Phần 1 của @prop:pths-transport-laws, giả thiết quy nạp về $v$ và $\tau_x$ cho
$$ \mathrm{transport}^{\mathrm{code}}(d_0(v) \bullet \ell_x, \varnothing) = \mathrm{transport}^{\mathrm{code}}(\ell_x, v) = \sigma_x(v) = v x . $$

Bước 4. Theo @lem:pths-encode-decode, $\mathrm{encode}(x, -)$ là một tương đương với nghịch đảo $\mathrm{decode}(x, -)$. Tại $\mathrm{pt}$, nghịch đảo là $d_0$. Điều này chứng minh phần 1.

Phần 2. Theo phần 1, $\mathrm{pt} = \mathrm{pt}$ tương đương với tập hợp $\mathrm{Red}(A)$, nên nó là một tập hợp. Khẳng định rằng $x = x$ là một tập hợp là một mệnh đề với mỗi $x$, nên nó đúng với mọi $x : W_A$ theo sự kiện thứ nhất ở trên. Theo @lem:ntyp-loops-level, $W_A$ là một $1$-kiểu. Cuối cùng, $\lvert \cdot \rvert_0 : (\mathrm{pt} = \mathrm{pt}) \to \pi_1(W_A, \mathrm{pt})$ là một tương đương theo @cor:trnc-of-ntype.

Phần 3. Ta khẳng định rằng $\mathrm{transport}^{\mathrm{code}}(d_0(v), u) = \mathrm{red}(u v)$ với mỗi từ rút gọn $u$ và mỗi từ $v$. Ta dùng quy nạp theo độ dài của $v$. Với $v \equiv \varnothing$, vế trái là $u$ theo phán đoán, và $u = \mathrm{red}(u)$. Với $v x$, phần 1 của @prop:pths-transport-laws, đường $\tau_x$ và giả thiết quy nạp cho
$$ \mathrm{transport}^{\mathrm{code}}(d_0(v) \bullet \ell_x, u) = \sigma_x\bigl(\mathrm{transport}^{\mathrm{code}}(d_0(v), u)\bigr) = \sigma_x(\mathrm{red}(u v)) \equiv \mathrm{red}(u v x) . $$
Cho $p$ và $q$ là các vòng tại $\mathrm{pt}$, với $u := \mathrm{encode}(\mathrm{pt}, p)$ và $v := \mathrm{encode}(\mathrm{pt}, q)$. Theo phần 1, $q = d_0(v)$. Vậy
$$ \mathrm{encode}(\mathrm{pt}, p \bullet q) = \mathrm{transport}^{\mathrm{code}}(q, u) = \mathrm{transport}^{\mathrm{code}}(d_0(v), u) = \mathrm{red}(u v) . $$

Gọi $\varphi : \pi_1(W_A, \mathrm{pt}) \to \mathrm{Red}(A)$ là tương đương của phần 2, nên $\varphi(\lvert p \rvert_0) = \mathrm{encode}(\mathrm{pt}, p)$. Theo quy nạp trên phép chặt cụt, $\varphi(g \cdot h) = \varphi(g) \cdot \varphi(h)$ với mọi $g$ và $h$. Mỗi từ rút gọn là $\varphi(g)$ với một $g$ nào đó, nên luật kết hợp trong $\mathrm{Red}(A)$ suy ra từ luật kết hợp trong $\pi_1(W_A, \mathrm{pt})$. Đơn vị là $\varphi(\lvert \mathrm{refl} \rvert_0) = \varnothing$, và nghịch đảo của $\varphi(g)$ là $\varphi(g^{-1})$. Vậy $\mathrm{Red}(A)$ là một nhóm và $\varphi$ là một đẳng cấu. Các phần tử và tích của $\mathrm{Red}(A)$ chính là các phần tử và tích của @def:pres-free-group.
:::

Với $A := \mathbf{1}$, các từ rút gọn là $a^n$ và $a^{-n}$, và ta được lại đường tròn. @exr:scir-free-hom chứng minh rằng tích của $\mathrm{Red}(A)$ có tính kết hợp mà không dùng các vòng, và @exr:scir-bouquet-suspension chỉ ra $W_A \simeq \Sigma(A + \mathbf{1})$.

Không gian toàn phần $\sum_{x : W_A} \mathrm{code}(x)$ co rút được. Điều này suy ra từ phần 1 theo @thm:eqvt-fundamental-identity, vì $\mathrm{encode}(x, -)$ đưa $\mathrm{refl}$ tới $\varnothing$. Theo @cor:hits-flattening-coequalizer, không gian toàn phần tương đương với bộ đối cân bằng của hai ánh xạ $(a, w) \mapsto (\star, w)$ và $(a, w) \mapsto (\star, \sigma_{a^{+}}(w))$. Ta viết $w$ cho điểm $(\star, w)$. Vậy không gian toàn phần là một đồ thị. Các điểm của nó là các từ rút gọn, và mỗi chữ cái $a$ nối $w$ với $\sigma_{a^{+}}(w)$. Với $A := \mathbf{2}$, đó là cây của @fig:scir-tree, với bốn cạnh tại mỗi điểm. Co rút được có nghĩa là đồ thị liên thông và không có chu trình, như một cây.

::: figure fig:scir-tree {fig=f11-scir-tree width=0.85}
Không gian toàn phần của họ mã trên hình số tám, vẽ tới độ dài $3$. Mỗi điểm là một từ rút gọn theo $a$ và $b$, bắt đầu với từ rỗng ở tâm. Một cạnh sang phải hoặc sang trái là phép nhân với $a^{\pm 1}$, và một cạnh lên trên hoặc xuống dưới là phép nhân với $b^{\pm 1}$. Đồ thị là một cây, và nó co rút được.
:::

## Các tập hợp không có đẳng thức quyết định được

Với một tập hợp $A$ không có đẳng thức quyết định được, ta không có phép thử trong $\sigma_x$, và nhóm tự do được định nghĩa là một thương tập hợp của tất cả các từ. Nhóm cơ bản của $W_A$ vẫn là nhóm tự do trên $A$. Cuốn sách năm 2013 dùng định lý van Kampen của nó để mô tả $\pi_1(\Sigma B)$ với một kiểu $B$ có một điểm $b$. Nhóm này có các phần tử của $\lVert B \rVert_0$ làm các phần tử sinh và có một hệ thức duy nhất $\lvert b \rvert_0 = e$. Các chi tiết được để lại cho phần bài tập của cuốn sách [@hottbook2013, Section 8.7.1]. Với $B := A + \mathbf{1}$ và điểm $\mathrm{inr}(\star)$, đây là nhóm tự do trên $A$. Ta phát biểu điều này mà không chứng minh.

Liệu $W_A$ có là một $1$-kiểu với mọi tập hợp $A$ hay không là một câu hỏi khó hơn. Với $A$ có đẳng thức quyết định được, đó là phần 2 của @thm:scir-bouquet. Ở dạng $W_A \simeq \Sigma(A + \mathbf{1})$, nó là một trường hợp của Bài tập 8.2 trong cuốn sách [@hottbook2013, Chapter 8, Exercises]. Bài tập đó yêu cầu chỉ ra rằng $\Sigma B$ là một $1$-kiểu với mỗi tập hợp $B$ có đẳng thức quyết định được. Cuốn sách ghi lại trường hợp một tập hợp $B$ bất kỳ như một bài toán mở. Kraus và Altenkirch đã chứng minh rằng $\lVert \Omega \Sigma(A + \mathbf{1}) \rVert_1$ là một tập hợp với mỗi tập hợp $A$ [@krausaltenkirch2018]. Tính tới tháng 12 năm 2026, một bản thảo của Wärn, chưa được bình duyệt, đưa ra một chứng minh rằng một đối tích thớ của các tập hợp theo hai ánh xạ giữa các tập hợp là một $1$-kiểu [@warn2024]. Điều này sẽ trả lời câu hỏi cho mọi tập hợp $A$.

::: check chk:scir-bouquet

1. Rút gọn từ $b a a^{-1} b^{-1} a$ bằng các ánh xạ $\sigma_x$.
2. Chứng minh của @thm:scir-bouquet dùng đẳng thức quyết định được trên $A$ ở đâu?
3. Với $A := \mathbf{1}$, có những từ rút gọn nào, và chúng ứng với những số nguyên nào?
:::
