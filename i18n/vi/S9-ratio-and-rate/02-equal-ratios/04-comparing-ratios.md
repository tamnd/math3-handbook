---
title: So sánh các tỉ số
source: content/S9-ratio-and-rate/02-equal-ratios/04-comparing-ratios.md
source_hash: "364ef3c2"
translator: agent
reviewed_by: ""
---

Hãy trở lại với hai bình của @fig:eqr-opening. Bình A có 2 cốc siro cho mỗi 3 cốc nước, và bình B có 3 cốc siro cho mỗi 5 cốc nước. Không tỉ số nào là bản phóng của tỉ số kia: $3 \div 2 = 1.5$, nhưng $3 \times 1.5 = 4.5$, không phải 5. Vậy hai cách pha không giống nhau. Cách pha nào đậm hơn? Mục này cho mỗi cách pha một số, để ta có thể so sánh hai cách pha như so sánh hai số.

## Một số cho mỗi tỉ số

Trong bình A có 2 cốc siro cho mỗi 3 cốc nước. Vậy cứ mỗi cốc nước thì có $2 \div 3 = \tfrac{2}{3}$ cốc siro. Trong bình B, cứ mỗi cốc nước thì có $3 \div 5 = \tfrac{3}{5}$ cốc siro.

::: definition def:eqr-value (Giá trị của tỉ số) {lean="none: school name for the quotient a / b; the proposition below gives the content"}
**Giá trị của tỉ số** $a : b$, với $b$ lớn hơn 0, là số $a \div b = \tfrac{a}{b}$. Nó cho bạn biết có bao nhiêu đại lượng thứ nhất ứng với 1 đơn vị của đại lượng thứ hai.
:::

Giá trị của $2 : 3$ là $\tfrac{2}{3}$, và giá trị của $3 : 5$ là $\tfrac{3}{5} = 0.6$. Giá trị của $4 : 6$ là $\tfrac{4}{6} = \tfrac{2}{3}$, bằng giá trị của $2 : 3$. Điều này không phải ngẫu nhiên: $4 : 6$ và $2 : 3$ bằng nhau. Giá trị của $6 : 2$ là 3, và giá trị của $2 : 6$ là $\tfrac{1}{3}$. Vậy thứ tự của các số hạng làm thay đổi giá trị, cũng như nó làm thay đổi tỉ số.

::: proposition prop:eqr-values (Các giá trị bằng nhau)
Hai tỉ số $a : b$ và $c : d$ của các số lớn hơn 0 bằng nhau khi và chỉ khi giá trị của chúng bằng nhau, tức là khi $\tfrac{a}{b} = \tfrac{c}{d}$.
:::

::: proof
Có hai điều cần chứng minh. Thứ nhất, giả sử hai tỉ số bằng nhau. Khi đó có một số $k$ với $c = k \times a$ và $d = k \times b$. Vậy $\tfrac{c}{d} = \tfrac{k \times a}{k \times b}$. Khi bạn nhân tử số và mẫu số của một phân số với cùng một số, bạn được một phân số bằng nó. Vậy $\tfrac{c}{d} = \tfrac{a}{b}$, và hai giá trị bằng nhau.

Thứ hai, giả sử hai giá trị bằng nhau, $\tfrac{a}{b} = \tfrac{c}{d}$. Đặt $k = c \div a$, để $c = k \times a$. Ta phải chỉ ra rằng $d = k \times b$. Giá trị $\tfrac{c}{d}$ là $c$ chia cho $d$, nên $d$ là $c$ chia cho giá trị đó. Giá trị đó là $\tfrac{a}{b}$, nên $d = c \div \tfrac{a}{b} = c \times \tfrac{b}{a} = (c \div a) \times b = k \times b$. Vậy cùng một số $k$ đưa $a$ đến $c$ và $b$ đến $d$, và hai tỉ số bằng nhau.
:::

Mệnh đề này cho một phép kiểm tra luôn dùng được. Để kiểm tra hai tỉ số có bằng nhau không, hãy tìm giá trị của chúng và so sánh. Giá trị của $6 : 8$ và $9 : 12$ đều là 0.75, nên $6 : 8 = 9 : 12$. Giá trị của $3 : 4$ và $5 : 6$ là 0.75 và khoảng 0.83, nên hai tỉ số này không bằng nhau.

## So sánh theo giá trị

Khi hai tỉ số so sánh cùng những đại lượng theo cùng một thứ tự, tỉ số có giá trị lớn hơn có nhiều đại lượng thứ nhất hơn ứng với mỗi đơn vị của đại lượng thứ hai. @fig:eqr-values đặt giá trị của hai bình trên một trục số.

::: figure fig:eqr-values {fig=s9-eqr-values width=0.85}
Giá trị của các tỉ số trên một trục số. Giá trị của $3 : 5$ là 0.6. Hai tỉ số $2 : 3$ và $4 : 6$ có cùng giá trị $\tfrac{2}{3}$, nên chúng ở cùng một điểm.
:::

Bình A có giá trị $\tfrac{2}{3}$, khoảng 0.67, và bình B có giá trị 0.6. Bình A có nhiều siro hơn ứng với mỗi cốc nước, nên bình A đậm hơn. Đây là đáp số mà ta đã tìm được bằng các phần của toàn thể ở phần mở đầu của chương.

::: example ex:eqr-compare-value (Hai loại sơn)
Sơn P có 5 lít sơn đỏ cho mỗi 4 lít sơn trắng. Sơn Q có 7 lít sơn đỏ cho mỗi 6 lít sơn trắng. Loại sơn nào đỏ hơn?

Bước 1. Viết cả hai tỉ số theo cùng một thứ tự: đỏ với trắng. P là $5 : 4$ và Q là $7 : 6$.

Bước 2. Tìm các giá trị. $5 \div 4 = 1.25$ và $7 \div 6$ khoảng 1.17.

Bước 3. So sánh. P có nhiều sơn đỏ hơn ứng với mỗi lít sơn trắng, nên sơn P đỏ hơn.
:::

## So sánh bằng một số hạng chung

Bạn cũng có thể làm cho một số hạng bằng nhau ở cả hai tỉ số, như khi bạn quy đồng mẫu số hai phân số. Các số hạng thứ nhất của $2 : 3$ và $3 : 5$ là 2 và 3, và một bội chung là 6. Nhân bình A với 3 và bình B với 2: $2 : 3 = 6 : 9$ và $3 : 5 = 6 : 10$. Bây giờ cả hai bình đều có 6 cốc siro, như trong @fig:eqr-common-term.

::: figure fig:eqr-common-term {fig=s9-eqr-common-term width=0.85}
Một số hạng chung. (a) Bình A là $6 : 9$. (b) Bình B là $6 : 10$. Lượng siro như nhau, và bình B có nhiều nước hơn, nên bình B nhạt hơn.
:::

Với cùng lượng siro, bình nào ít nước hơn thì đậm hơn. Bình A có 9 cốc nước và bình B có 10 cốc. Vậy bình A đậm hơn, khớp với các giá trị. Bạn cũng có thể làm cho các số hạng thứ hai bằng nhau: $2 : 3 = 10 : 15$ và $3 : 5 = 9 : 15$. Với cùng lượng nước, bình A có nhiều siro hơn.

::: example ex:eqr-compare-common (Hai lớp học)
Lớp X có 12 bạn nữ cho mỗi 15 bạn nam. Lớp Y có 8 bạn nữ cho mỗi 10 bạn nam. Hai lớp có cùng tỉ lệ bạn nữ và bạn nam không?

Bước 1. Chọn một số hạng chung. Các số hạng thứ nhất là 12 và 8, và 24 là một bội chung.

Bước 2. Phóng cả hai tỉ số. $12 : 15 = 24 : 30$ và $8 : 10 = 24 : 30$.

Bước 3. So sánh. Hai tỉ số như nhau, nên hai lớp có cùng tỉ lệ. Ở dạng tối giản, cả hai đều là $4 : 5$.
:::

::: pitfall pit:eqr-one-term (Đừng chỉ so sánh một số hạng)
Leo nói rằng bình B đậm hơn vì nó có 3 cốc siro còn bình A chỉ có 2. Bạn ấy nhìn một số hạng và quên số hạng kia. Một tỉ số là một phép so sánh hai đại lượng, nên bạn phải dùng cả hai số hạng: dùng các giá trị, hoặc làm cho một số hạng bằng nhau. Hãy kiểm tra thêm rằng cả hai tỉ số theo cùng một thứ tự. Giá trị của siro với nước và giá trị của nước với siro cho hai đáp số ngược nhau.
:::

::: check chk:eqr-comparing-ratios
1. Tìm giá trị của $3 : 4$, $9 : 12$ và $4 : 3$. Hai tỉ số nào bằng nhau?
2. Nước cam R có 2 cốc nước cốt cam cho mỗi 5 cốc nước. Nước cam S có 3 cốc nước cốt cam cho mỗi 7 cốc nước. Loại nước cam nào đậm hơn? Hãy dùng các giá trị.
3. Trả lời lại câu 2 bằng một số hạng thứ nhất chung.
4. Hỗn hợp cát với xi măng của Mai là $5 : 2$. Hỗn hợp xi măng với cát của Leo là $1 : 3$. Hỗn hợp của ai có nhiều cát hơn ứng với mỗi xô xi măng?
:::
