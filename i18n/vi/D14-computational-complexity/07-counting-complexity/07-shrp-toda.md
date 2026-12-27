---
title: "Định lý Toda"
source: content/D14-computational-complexity/07-counting-complexity/07-shrp-toda.md
source_hash: "e74164e3"
translator: agent
reviewed_by: ""
---

Trong @sec:shrp-parity, một tập thuộc hệ phân cấp đã trở thành một câu hỏi về tính chẵn lẻ có dùng đồng xu ngẫu nhiên. Các đồng xu biến mất nếu ta đếm những từ tốt, trong đó mỗi từ gồm các kết quả tung. S. Toda đã tìm ra cách làm việc này chỉ với một số đếm [@toda1991].

::: theorem thm:shrp-toda (Toda) {lean="none: Mathlib chưa có hệ phân cấp đa thức và chưa có lớp nào gồm các hàm đếm"}
Ta có $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$. Với mỗi $A \in \mathrm{PH}$, có một hàm $G \in \mathrm{\#P}$ sao cho một máy tất định quyết định trong thời gian đa thức xem $x \in A$ hay không, chỉ với một câu hỏi $G(x)$.
:::

Đây là [[toda-theorem|**định lý Toda**]]. Chứng minh có bốn bước.

1. Theo @thm:shrp-ph-parity, có một hàm $f \in \mathrm{\#P}$ sao cho $f(\langle x, w \rangle)$ lẻ với phần lớn các từ $w$ gồm các kết quả tung nếu $x \in A$, và chỉ với một số ít $w$ nếu $x \notin A$.
2. Ta muốn biết số $N$ các từ $w$ có giá trị lẻ. Tổng của tất cả các giá trị không cho thấy số này, vì ta chỉ biết mỗi giá trị theo môđun $2$.
3. Một đa thức làm thay đổi các giá trị. Các giá trị lẻ trở thành $-1$ theo môđun một lũy thừa lớn của $2$, và các giá trị chẵn trở thành $0$ theo môđun cùng lũy thừa đó.
4. Khi đó tổng của các giá trị mới là $-N$ theo môđun lũy thừa này, và ta đọc được $N$ từ tổng.

## Một đa thức giữ nguyên hai thặng dư

::: lemma lem:shrp-toda-polynomial (Đa thức Toda) {lean="none: hai quy tắc chia hết cho một đa thức, với một chứng minh dài hai dòng"}
Đặt $g(t) = 4 t^3 + 3 t^4$, và cho $m \geq 1$ và $t$ là các số nguyên.

1. Nếu $t \equiv 0 \pmod m$, thì $g(t) \equiv 0 \pmod{m^2}$.
2. Nếu $t \equiv -1 \pmod m$, thì $g(t) \equiv -1 \pmod{m^2}$.
:::

::: proof
Phần 1 đúng vì $t^2$ là ước của $g(t)$. Phần 2 suy ra từ
$$ g(t) + 1 = 3 t^4 + 4 t^3 + 1 = (t + 1)^2 (3 t^2 - 2 t + 1) , $$
vì $m^2$ là ước của $(t+1)^2$.
:::

Vì sao lại là đa thức này? Đa thức này có nghiệm kép tại $0$, và $g + 1$ có nghiệm kép tại $-1$. Các hệ số của $g$ không âm, nên $g$ cho một quy tắc tạo chứng chỉ.

Mỗi bước bình phương môđun. Ta viết $g^{(i)}$ cho $g$ áp dụng $i$ lần, với $g^{(0)}(t) = t$. Với số lẻ $t$ ta có $t \equiv -1 \pmod 2$, do đó
$$ g^{(i)}(t) \equiv \begin{cases} -1 & \text{với số lẻ } t , \\ 0 & \text{với số chẵn } t , \end{cases} \pmod{2^{2^i}} . $$ {#eq:shrp-toda}

::: example ex:shrp-toda-residues (Từ 4 đến 16 và 256)
Số $3$ đồng dư với $-1$ theo môđun $4$, và $g(3) = 108 + 243 = 351 = 21 \cdot 16 + 15$ đồng dư với $-1$ theo môđun $16$. Số $15$ đồng dư với $-1$ theo môđun $16$, và $g(15) = 13\,500 + 151\,875 = 165\,375 = 645 \cdot 256 + 255$ đồng dư với $-1$ theo môđun $256$.
:::

::: lemma lem:shrp-iterate (Hàm lặp là một số đếm) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm"}
Cho $f \in \mathrm{\#P}$, và cho $i(x)$ là một số mà một máy Turing tính được từ $x$ trong thời gian đa thức, với $4^{i(x)} \leq p(|x|)$ cho một đa thức $p$ nào đó. Khi đó hàm $x \mapsto g^{(i(x))}(f(x))$ thuộc $\mathrm{\#P}$.
:::

::: proof
Viết $g(t) = t^3 + t^3 + t^3 + t^3 + t^4 + t^4 + t^4$, và cho $t$ là số chứng chỉ thuộc một loại nào đó. Khi đó $g(t)$ đếm các cặp. Phần thứ nhất của một cặp là một số từ $1$ đến $7$ và chỉ ra một số hạng. Phần thứ hai là một danh sách gồm ba hoặc bốn chứng chỉ, tùy theo số hạng đó. Với $g^{(i)}(f(x))$ ta được một cây. Cây này có không quá $4^i$ lá, và mỗi lá là một chứng chỉ cho $f(x)$. Cây có kích thước đa thức, và một máy kiểm tra từng phần của cây.
:::

Số $i$ phải nhỏ, vì kích thước của cây là hàm mũ theo $i$. Môđun $2^{2^i}$ tăng nhanh hơn nhiều.

## Chứng minh

::: proof {of=thm:shrp-toda}
Cho $A \in \mathrm{PH}$. Theo @thm:shrp-ph-parity với đa thức hằng $2$, có một tập $B \in \mathrm{\oplus P}$ và một đa thức $r$ sao cho hai mệnh đề $x \in A$ và $\langle x, w \rangle \in B$ không khớp nhau với không quá một phần tư số từ $w$ có độ dài $r = r(|x|)$. Cho $f \in \mathrm{\#P}$ là hàm ứng với $B$, và gọi $N$ là số các từ $w \in \{0, 1\}^r$ mà $f(\langle x, w \rangle)$ là số lẻ. Khi đó $N \geq \frac34 \cdot 2^r$ nếu $x \in A$, và $N \leq \frac14 \cdot 2^r$ nếu $x \notin A$.

Đặt $i = \lceil \log (r + 1) \rceil$ và $K = 2^i$. Vậy $r + 1 \leq K < 2 (r + 1)$. Đặt
$$ G(x) = \sum_{w \in \{0, 1\}^r} g^{(i)} \left( f(\langle x, w \rangle) \right) . $$
Vì $4^i = K^2 < 4 (r+1)^2$, từ @lem:shrp-iterate và @lem:shrp-closure ta có $G \in \mathrm{\#P}$. Theo @eq:shrp-toda, mỗi số hạng là $-1$ hoặc $0$ theo môđun $2^K$, và số hạng là $-1$ với đúng $N$ từ. Vậy
$$ G(x) \equiv -N \pmod{2^K} , \qquad 0 \leq N \leq 2^r < 2^K . $$ {#eq:shrp-toda-sum}

Máy này tính $r$ và $K$, hỏi giá trị $G(x)$, rồi lấy $K$ chữ số nhị phân cuối cùng của câu trả lời. Các chữ số này cho số dư của $-G(x)$ theo môđun $2^K$, và số dư này là $N$. Máy chấp nhận nếu $N > 2^{r-1}$.
:::

@fig:shrp-toda minh họa chứng minh với ba đồng xu. Ở đây $i = 2$ và $K = 4$, và hai bước dẫn từ môđun $2$ đến $4$ rồi đến $16 > 2^3$.

::: figure fig:shrp-toda {fig=d14-shrp-toda width=1}
Tám từ gồm các kết quả tung, với các số đếm $5, 3, 4, 7, 1, 9, 2, 3$. Mỗi bước áp dụng đa thức $g$ và bình phương môđun. Sáu số đếm lẻ trở thành $15 = -1$ theo môđun $16$. Tổng của hàng cuối cùng là $90 = 5 \cdot 16 + 10$, và $10 = 16 - 6$ cho thấy $N = 6$.
:::

## Định lý nói lên điều gì

Một tập trong $\mathrm{PP}$ cho biết một số đếm có lớn hơn một nửa hay không. Bằng tìm kiếm nhị phân, một tập như vậy tìm được toàn bộ số đếm (@exr:shrp-pp-oracle), và do đó $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$. Theo @thm:shrp-zero-one, một máy có lời sấm cho vĩnh thức của các ma trận có phần tử là $0$ và $1$ quyết định được mỗi tập trong $\mathrm{PH}$ trong thời gian đa thức.

::: corollary cor:shrp-above (Đếm chính xác và các mức) {lean="none: Mathlib chưa có hệ phân cấp đa thức"}
Nếu $\mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{PH}$, thì $\mathrm{PH} = \Sigma_k^p$ với một $k$ nào đó.
:::

::: proof
Gọi $D$ là tập tất cả các $\langle \varphi, 1^i \rangle$ sao cho chữ số nhị phân thứ $i$ của $\mathrm{\#SAT}(\varphi)$ là $1$. Tập này thuộc $\mathrm{P}^{\mathrm{\#P}}$, nên theo giả thiết nó thuộc một $\Sigma_j^p$ nào đó. Một máy có lời sấm $D$ tìm được mọi chữ số của $\mathrm{\#SAT}(\varphi)$. Theo @thm:shrp-sharp-sat, máy trả lời được mọi câu hỏi về các hàm trong $\mathrm{\#P}$. Do đó $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{P}^D \subseteq \Delta_{j+1}^p \subseteq \Sigma_{j+1}^p$. Lấy $k = j + 1$.
:::

::: check chk:shrp-toda
1. Một tập $A$ dùng $r = 7$ đồng xu trong chứng minh. Chứng minh lấy $i$ và $K$ bằng bao nhiêu, và môđun là số nào?
2. Trong bốn từ gồm các kết quả tung, có ba từ có số đếm lẻ. Hàng cuối cùng theo nghĩa của @fig:shrp-toda có môđun $16$. Thặng dư của $G(x)$ là bao nhiêu?
3. Vì sao chứng minh không dùng $h(t) = t^2$ thay cho $g$? Điều gì xảy ra với các thặng dư $0$ và $-1$?
:::
