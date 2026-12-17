---
title: Chứng minh
source: content/S12-geometry-and-transformations/08-root-two/03-irr-proof.md
source_hash: "8f875a11"
translator: agent
reviewed_by: ""
---

Chứng minh dùng số chẵn và số lẻ. Một số tự nhiên là số chẵn khi nó bằng $2k$ với một số tự nhiên $k$, và là số lẻ khi nó bằng $2k + 1$. Mỗi số tự nhiên là số chẵn hoặc số lẻ, và không thể là cả hai.

::: proposition prop:irr-odd-square (Bình phương của một số lẻ)
Bình phương của một số lẻ là một số lẻ. Vậy nếu $p^2$ chẵn thì $p$ chẵn.
:::

::: proof
Cho $p = 2k + 1$ là số lẻ. Khi đó
$$
p^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,
$$
và số này lẻ. Bây giờ cho $p^2$ chẵn. Nếu $p$ lẻ thì $p^2$ lẻ, như phần thứ nhất cho thấy. Vậy $p$ không lẻ, và $p$ chẵn.
:::

@fig:irr-odd-square minh họa phần thứ nhất bằng các chấm. Một hình vuông gồm $2k + 1$ hàng, mỗi hàng $2k + 1$ chấm, là bốn khối $k$ nhân $k$ chấm, bốn dải $k$ chấm, và một chấm ở tâm. Bỏ chấm ở tâm đi, các chấm còn lại ghép được thành từng cặp.

::: figure fig:irr-odd-square {fig=s12-irr-odd-square width=0.4}
Một hình vuông 7 nhân 7 chấm, với $k = 3$. Bốn khối 3 nhân 3 chấm, bốn dải 3 chấm và một chấm ở tâm. Vậy $7^2 = 4 \cdot 9 + 4 \cdot 3 + 1$ là số lẻ.
:::

## Chứng minh phản chứng

Chứng minh của định lý tiếp theo có một dạng mà bạn chưa gặp nhiều. Để chứng minh một câu là đúng, hãy giả sử rằng nó sai. Sau đó lập luận từng bước cho đến khi bạn được một câu không thể xảy ra, chẳng hạn “số này vừa chẵn vừa lẻ”. Một lập luận đúng không thể bắt đầu từ một câu đúng và kết thúc ở một câu không thể xảy ra. Vậy giả sử ban đầu là sai, và câu đó đúng. Dạng này là chứng minh phản chứng.

::: theorem thm:irr-root-two ($\sqrt{2}$ không phải là một phân số)
Không có các số tự nhiên $p$ và $q \ge 1$ thỏa mãn $\left(\frac{p}{q}\right)^2 = 2$. Vậy $\sqrt{2}$ không phải là một phân số.
:::

::: proof
Giả sử có các số như vậy. Mỗi phân số có một dạng tối giản, nên ta có thể chọn $\frac{p}{q}$ là phân số tối giản: $p$ và $q$ không có ước chung nào lớn hơn 1. Như trong @sec:irr-search, $p^2 = 2q^2$. Vậy $p^2$ chẵn, và theo @prop:irr-odd-square, $p$ chẵn. Viết $p = 2m$. Khi đó $4m^2 = 2q^2$, nên $q^2 = 2m^2$. Bây giờ $q^2$ chẵn, nên $q$ cũng chẵn. Khi đó $p$ và $q$ có ước chung 2. Điều này không thể xảy ra với một phân số tối giản. Vậy giả sử là sai, và không có phân số nào như vậy.
:::

@fig:irr-proof-chain vẽ các bước của chứng minh thành một hàng. Ô đầu tiên là giả sử, và ô cuối cùng mâu thuẫn với nó.

::: figure fig:irr-proof-chain {fig=s12-irr-proof-chain width=0.95}
Các bước chứng minh @thm:irr-root-two. Giả sử nằm trong ô đầu tiên. Mỗi mũi tên là một bước. Ô cuối cùng nói rằng phân số không tối giản, điều này mâu thuẫn với ô đầu tiên.
:::

Vì sao ta đòi hỏi phân số tối giản? Không có điều đó, chứng minh chỉ cho thấy $p$ và $q$ đều chẵn. Khi đó $\frac{p}{q} = \frac{p/2}{q/2}$, và phân số này có mẫu nhỏ hơn, nên ta có thể làm lại các bước đó. Các mẫu số ngày càng nhỏ hơn, nhưng một số tự nhiên $q \ge 1$ không thể nhỏ đi mãi mãi. Phân số tối giản gộp tất cả các bước này thành một.

::: definition def:irr-irrational (Số vô tỉ)
Một số trên trục số không phải là số hữu tỉ là một **số vô tỉ**.
:::

Số $\sqrt{2}$ dương, nên nếu nó là số hữu tỉ thì nó là một phân số $\frac{p}{q}$. Theo @thm:irr-root-two, nó không phải vậy. Vậy $\sqrt{2}$ là số vô tỉ. Đó là số vô tỉ đầu tiên của bộ sách.

## Một chứng minh bằng các hình vuông

Còn có một chứng minh bằng hình vẽ. Giả sử $p^2 = 2q^2$ với các số tự nhiên $p > q \ge 1$, và lấy $p$ nhỏ nhất như vậy. Vẽ một hình vuông cạnh $p$, và đặt hai hình vuông cạnh $q$ vào hai góc của nó, như trong @fig:irr-squares-proof.

::: figure fig:irr-squares-proof {fig=s12-irr-squares-proof width=0.45}
Một hình vuông cạnh $p$ với hai hình vuông cạnh $q$ ở hai góc đối nhau. Chúng chồng lên nhau trong một hình vuông cạnh $2q - p$, và chừa ra hai hình vuông ở góc cạnh $p - q$ không bị phủ.
:::

Hai hình vuông cạnh $q$ có tổng diện tích $2q^2 = p^2$, bằng diện tích hình vuông lớn. Vậy phần diện tích chúng phủ hai lần, tức hình vuông ở giữa, bằng phần diện tích chúng không phủ, tức hai hình vuông ở góc:
$$
(2q - p)^2 = 2(p - q)^2 .
$$
Các số $2q - p$ và $p - q$ là số tự nhiên. Chúng khác 0, vì $q < p < 2q$, suy ra từ $q^2 < p^2 < 4q^2$. Và $2q - p < p$. Vậy ta có một nghiệm nhỏ hơn, và điều này mâu thuẫn với cách chọn $p$.

::: check chk:irr-proof
1. $15^2$ chẵn hay lẻ? Hãy trả lời mà không tính nó.
2. Trong chứng minh @thm:irr-root-two, vì sao ta có thể giả sử phân số là tối giản?
3. Lấy $p = 17$ và $q = 12$ trong @fig:irr-squares-proof. Tính $2q - p$ và $p - q$, và so sánh $(2q - p)^2$ với $2(p - q)^2$.
:::
