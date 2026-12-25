---
title: "Entropy tương đối, thông tin tương hỗ và xử lý dữ liệu"
source: content/P5-information-theory/02-divergence-information/index.md
source_hash: "a7d94646"
translator: agent
reviewed_by: ""
---

Một bit cân đối được sao chép mười lần, mỗi lần từ bản sao ngay trước đó. Mỗi lần sao chép đảo bit với xác suất $0.1$. Bản sao cuối cùng còn cho biết bao nhiêu về bit đầu tiên? @fig:mutu-processing cho câu trả lời ở mỗi bước. Một lần sao chép giữ lại $0.531$ bit, hai lần sao chép giữ lại $0.320$ bit, và bản sao thứ mười chỉ còn giữ $0.008$ bit.

::: figure fig:mutu-processing {fig=p5-mutu-processing width=1.0}
Thông tin về bit đầu tiên $X_0$ còn lại trong bản sao $X_k$, với $k = 0, \ldots, 10$. Mỗi lần sao chép bị sai với xác suất $0.1$. Các cột là các giá trị chính xác. Đường nét đứt là cận $0.64^k$ của chương này.
:::

Các cột chỉ có thể thấp dần, vì không bản sao nào có thể biết về bit đầu tiên nhiều hơn bản sao ngay trước nó. Đó là bất đẳng thức xử lý dữ liệu. Trong ví dụ này, mỗi bước còn làm mất một phần cố định: ít nhất $36$ phần trăm của lượng thông tin còn lại trước bước đó.

Đứng sau tất cả những điều đó là một đại lượng, độ phân kỳ $D(p \,\Vert\, q)$ của hai phân phối. Đó là cái giá của niềm tin $q$ khi $p$ là phân phối đúng. Thông tin tương hỗ là độ phân kỳ của phân phối của một cặp so với phân phối của hai biến độc lập. Khi đó các bất đẳng thức cho độ phân kỳ trở thành các bất đẳng thức cho thông tin, cho các kiểm định giữa hai giả thuyết, và cho các phân phối có entropy lớn nhất.

## Mục tiêu

Sau chương này bạn có thể:

- tính độ phân kỳ của hai phân phối và thông tin giữa hai biến, và nói các con số đó có nghĩa gì với một người chơi và với một kiểm định;
- khai triển độ phân kỳ và thông tin bằng các quy tắc dây chuyền của chúng, và tránh các hình ảnh sai về ba biến;
- chứng minh bất đẳng thức tổng lôgarit, và từ đó suy ra tính lồi và bất đẳng thức xử lý dữ liệu;
- chặn lượng thông tin còn lại sau khi nhiễu tác động lên một bit và lên nhiều bit độc lập;
- dùng bất đẳng thức Pinsker để biến một độ phân kỳ thành một cận cho mọi biến cố;
- tìm số mũ của kiểm định tốt nhất giữa hai phân phối, với các cận tường minh cho một số hữu hạn mẫu;
- tìm phân phối có entropy lớn nhất khi cho trước các trung bình, và tìm phân phối của một tập lồi gần một phân phối cho trước nhất.

## Kiến thức cần có

Chương 1: @def:entr-entropy, @lem:entr-gibbs, @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning. Các bài tập còn dùng @thm:entr-concave và @cor:entr-subadditivity. P1: @def:jd-joint-pmf, @def:conditional-pmf, @def:independent-random-variables, @thm:chebyshev-inequality, @thm:variance-of-sum, @def:total-variation, @prop:markov-tv-formula, và @def:stationary-distribution cho hai bài tập. N1: @thm:taylor-lagrange, @thm:intermediate-value, @prop:derivative-sign-monotone, @prop:convex-second-derivative, và @prop:jensen-finite cho một bài tập. N3: @thm:cpt-heine-borel, @thm:mcont-extreme-value.

Như trong Chương 1, mọi tập $\mathcal{X}, \mathcal{Y}, \mathcal{Z}, \mathcal{U}$ đều hữu hạn và không rỗng, một phân phối trên $\mathcal{X}$ là một hàm $p \ge 0$ với $\sum_x p(x) = 1$, và $\log$ là lôgarit cơ số $2$. Ta viết $\ln$ cho lôgarit tự nhiên. Giá của $p$ là tập tất cả các $x$ với $p(x) > 0$. Phân phối đồng thời của $(X, Y)$ là $P_{XY}$, còn $P_X$ và $P_Y$ là các phân phối biên của nó. Từ $(x_1, \ldots, x_n)$ được viết là $x^n$, và $p^n$ là phân phối của $n$ mẫu độc lập lấy từ $p$.

Một kênh $W$ từ $\mathcal{X}$ đến $\mathcal{Y}$ cho mỗi đầu vào $x$ một phân phối $W_x$ trên $\mathcal{Y}$, với $W_x(y) = W(y \mid x)$. Nếu đầu vào có phân phối $p$, thì đầu ra có phân phối $pW$ với $(pW)(y) = \sum_x p(x) W_x(y)$. Kênh đối xứng nhị phân với nhiễu $p$ đảo một bit với xác suất $p$. Với hai xác suất $a$ và $b$ ta viết $a * b = a(1 - b) + b(1 - a)$. Đây là xác suất để đúng một trong hai biến cố độc lập có các xác suất này xảy ra.

Các chương trình của chương nằm trong `examples/P5/divergence/`.
