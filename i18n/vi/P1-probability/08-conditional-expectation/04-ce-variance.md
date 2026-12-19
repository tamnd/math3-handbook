---
title: Công thức phương sai có điều kiện
source: content/P1-probability/08-conditional-expectation/04-ce-variance.md
source_hash: "c2e45a11"
translator: agent
reviewed_by: ""
---

Mười hai cái cây mọc trong ba loại đất, mỗi loại bốn cây. Sau một tháng, chiều cao của chúng tính bằng xentimét là 2, 3, 3, 4 trong đất A, rồi 4, 5, 7, 8 trong đất B, và 6, 8, 10, 12 trong đất C. Trung bình của cả mười hai chiều cao là 6, và trung bình của bình phương các độ lệch so với 6 là $\frac{104}{12} = \frac{26}{3}$. Độ phân tán này đến từ đâu?

Một phần đến từ các loại đất: các trung bình nhóm 3, 6 và 9 khác nhau. Phần còn lại đến từ các cây bên trong mỗi loại đất, vốn khác nhau ngay cả trong một loại đất. Độ phân tán của các trung bình nhóm quanh 6 là $\frac13 (9 + 0 + 9) = 6$. Độ phân tán bên trong các nhóm là $\frac12$, $\frac52$ và $5$, với trung bình $\frac83$. Và $6 + \frac83 = \frac{26}{3}$, độ phân tán toàn phần. @fig:ce-total-variance cho thấy hai phần này.

::: figure fig:ce-total-variance {fig=p1-total-variance width=1}
Độ phân tán bên trong các nhóm và giữa các nhóm. (a) Chiều cao của mười hai cái cây trong ba loại đất, với trung bình của mỗi loại đất (các vạch ngắn) và trung bình của mọi cây (nét đứt). (b) Phương sai $\frac{26}{3}$ của mọi chiều cao là trung bình $\frac83$ của các phương sai bên trong các loại đất cộng với phương sai $6$ của các trung bình của các loại đất.
:::

Tổng này không phải ngẫu nhiên. Chọn ngẫu nhiên một trong mười hai cái cây, cho $X$ là loại đất của nó và $Y$ là chiều cao của nó. Khi đó trung bình nhóm của đất $x$ là $\mathbb{E}[Y \mid X = x]$, và độ phân tán bên trong đất $x$ là một phương sai của phân phối có điều kiện. Hai phần là một trung bình của các phương sai có điều kiện và một phương sai của các kỳ vọng có điều kiện. Mục này chứng minh rằng tổng đó đúng với mọi cặp $(X, Y)$ thuộc hai loại của ta.

## Định nghĩa

::: definition def:conditional-variance (Phương sai có điều kiện)
Cho $\mathbb{E}[Y^2] < \infty$, cho $X$ rời rạc hoặc cho $(X, Y)$ có mật độ đồng thời, và đặt $g(x) = \mathbb{E}[Y \mid X = x]$. **Phương sai có điều kiện** của $Y$ khi biết $X = x$ là phương sai của $Y$ theo phân phối có điều kiện,
$$ \operatorname{Var}(Y \mid X = x) = \mathbb{E}\big[(Y - g(x))^2 \mid X = x\big] = \mathbb{E}[Y^2 \mid X = x] - g(x)^2 . $$
Phương sai có điều kiện của $Y$ khi biết $X$ là biến ngẫu nhiên $\operatorname{Var}(Y \mid X) = v(X)$, trong đó $v(x) = \operatorname{Var}(Y \mid X = x)$.
:::

Dạng thứ hai của $\operatorname{Var}(Y \mid X = x)$ là @prop:variance-formula cho xác suất $\mathbb{P}(\cdot \mid X = x)$. Với @prop:ce-take-out, biến ngẫu nhiên này được viết là $\operatorname{Var}(Y \mid X) = \mathbb{E}\big[(Y - \mathbb{E}[Y \mid X])^2 \mid X\big] = \mathbb{E}[Y^2 \mid X] - \mathbb{E}[Y \mid X]^2$.

::: example ex:ce-variance-examples (Các phương sai có điều kiện)
1. Bốn lần tung (Mục 1): khi biết $X = x$, biến $Y$ là $x$ cộng số lần mặt ngửa của hai lần tung cân đối, nên $\operatorname{Var}(Y \mid X) = 2 \cdot \frac14 = \frac12$, một hằng số.
2. Hai chiếc xe buýt (Mục 2): khi biết $X = x$, biến $Y$ là $x$ cộng một thời gian mũ với cường độ 1, nên $\operatorname{Var}(Y \mid X) = 1$.
3. Con xúc xắc và các đồng xu: khi biết $N = n$, số $H$ có phân phối nhị thức với $n$ phép thử và xác suất $\frac12$, nên $\operatorname{Var}(H \mid N) = \frac{N}{4}$ (Chương 5).
4. Nếu $Y = h(X)$ là một hàm của $X$ thì $\operatorname{Var}(Y \mid X) = 0$: một khi bạn biết $X$, không có gì về $Y$ là ngẫu nhiên nữa.
:::

## Công thức

::: theorem thm:total-variance (Công thức phương sai có điều kiện)
Cho $\mathbb{E}[Y^2] < \infty$, và cho $X$ rời rạc hoặc cho $(X, Y)$ có mật độ đồng thời. Khi đó
$$ \operatorname{Var}(Y) = \mathbb{E}\big[\operatorname{Var}(Y \mid X)\big] + \operatorname{Var}\big(\mathbb{E}[Y \mid X]\big) . $$
:::

::: proof
Đặt $g(x) = \mathbb{E}[Y \mid X = x]$ và $v(x) = \operatorname{Var}(Y \mid X = x)$. Trước hết, mọi kỳ vọng trong công thức đều tồn tại. Biến $Y^2$ có kỳ vọng, nên theo @thm:tower-rule, biến $\mathbb{E}[Y^2 \mid X]$ có kỳ vọng, và kỳ vọng của nó là $\mathbb{E}[Y^2]$. Một phương sai thì không âm, nên $0 \le v(x) = \mathbb{E}[Y^2 \mid X = x] - g(x)^2$, và cả $v(x)$ lẫn $g(x)^2$ đều nằm giữa 0 và $\mathbb{E}[Y^2 \mid X = x]$. Do đó $v(X)$ và $g(X)^2$ có kỳ vọng.

Giờ lấy kỳ vọng của $\mathbb{E}[Y^2 \mid X] = v(X) + g(X)^2$. Quy tắc tháp cho
$$ \mathbb{E}[Y^2] = \mathbb{E}[v(X)] + \mathbb{E}[g(X)^2] . $$
Quy tắc tháp cũng cho $\mathbb{E}[g(X)] = \mathbb{E}[Y]$. Trừ $\mathbb{E}[Y]^2 = \mathbb{E}[g(X)]^2$ ở cả hai vế, và dùng @prop:variance-formula hai lần:
$$ \operatorname{Var}(Y) = \mathbb{E}[v(X)] + \mathbb{E}[g(X)^2] - \mathbb{E}[g(X)]^2 = \mathbb{E}[v(X)] + \operatorname{Var}(g(X)) . $$
:::

::: lean thm:total-variance
:::

Hai số hạng có tên trong thống kê. $\mathbb{E}[\operatorname{Var}(Y \mid X)]$ là phương sai trong nhóm, và $\operatorname{Var}(\mathbb{E}[Y \mid X])$ là phương sai giữa các nhóm. Phương pháp phân tích phương sai so sánh hai phần này.

Cả hai số hạng đều không âm, nên định lý cho hai bất đẳng thức. Thứ nhất, $\operatorname{Var}(\mathbb{E}[Y \mid X]) \le \operatorname{Var}(Y)$: các kỳ vọng có điều kiện phân tán ít hơn $Y$. Đẳng thức xảy ra đúng khi $\mathbb{E}[\operatorname{Var}(Y \mid X)] = 0$, tức là khi $Y$ là một hàm của $X$ với xác suất 1 (@exr:ce-variance-zero). Thứ hai, $\mathbb{E}[\operatorname{Var}(Y \mid X)] \le \operatorname{Var}(Y)$: tính trung bình, hiểu biết về $X$ làm $Y$ bớt bất định.

## Ví dụ mẫu: con xúc xắc và các đồng xu

Cho $N$ là một con xúc xắc cân đối và $H$ là số lần mặt ngửa trong $N$ lần tung một đồng xu cân đối. Ta tìm $\operatorname{Var}(H)$. Theo phần 3 của @ex:ce-variance-examples, $\operatorname{Var}(H \mid N) = \frac{N}{4}$, và $\mathbb{E}[H \mid N] = \frac{N}{2}$. Một con xúc xắc cân đối có $\mathbb{E}[N] = \frac72$ và $\operatorname{Var}(N) = \frac{35}{12}$ (Chương 4). Vậy
$$ \operatorname{Var}(H) = \mathbb{E}\Big[\frac{N}{4}\Big] + \operatorname{Var}\Big(\frac{N}{2}\Big) = \frac{7}{8} + \frac14 \cdot \frac{35}{12} = \frac{42}{48} + \frac{35}{48} = \frac{77}{48} \approx 1.60 . $$
Phần trong nhóm $\frac78$ là nhiễu của các đồng xu, và phần giữa các nhóm $\frac{35}{48}$ đến từ con xúc xắc.

::: pitfall pit:ce-variance-each-value (Phân tán ít hơn tính trung bình, không phải với mỗi giá trị)
Định lý nói rằng $\operatorname{Var}(Y \mid X = x)$ không vượt quá $\operatorname{Var}(Y)$ khi lấy trung bình theo $x$, không phải với mỗi $x$. Cho $X = 1$ với xác suất 0.9, và khi đó $Y = 0$; cho $X = 0$ với xác suất 0.1, và khi đó $Y = \pm 10$ với xác suất $\frac12$ mỗi giá trị. Khi đó $\operatorname{Var}(Y) = 10$, nhưng $\operatorname{Var}(Y \mid X = 0) = 100$. Tin về một biến cố hiếm có thể làm bạn kém chắc chắn hơn. Ngoài ra, công thức có $\operatorname{Var}(\mathbb{E}[Y \mid X])$, phương sai của kỳ vọng có điều kiện, chứ không phải $\mathbb{E}[\operatorname{Var}(Y \mid X)]$ hai lần.
:::

::: check chk:ce-variance
1. Với mười hai cái cây, hãy tính $\operatorname{Var}(Y \mid X = x)$ cho mỗi loại đất, và kiểm tra ba số ở phần mở đầu.
2. Cho $X$ đều trên $(0, 1)$, và khi biết $X = x$, cho $Y$ đều trên $(0, x)$. Hãy tìm $\operatorname{Var}(Y)$ bằng @thm:total-variance.
3. Có thể có $\operatorname{Var}(\mathbb{E}[Y \mid X]) = \operatorname{Var}(Y)$ khi $X$ và $Y$ độc lập không? Khi nào?
:::
