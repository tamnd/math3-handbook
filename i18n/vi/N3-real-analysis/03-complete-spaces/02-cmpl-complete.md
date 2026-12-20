---
title: Không gian đầy đủ
source: content/N3-real-analysis/03-complete-spaces/02-cmpl-complete.md
source_hash: "cb6f34f9"
translator: agent
reviewed_by: ""
---

::: definition def:cmpl-complete (Không gian mêtric đầy đủ)
Một không gian mêtric $X$ là một **không gian mêtric đầy đủ**, hay là **đầy đủ**, khi mỗi dãy Cauchy trong $X$ hội tụ về một điểm của $X$.
:::

::: lean def:cmpl-complete
:::

Cụm từ “của $X$” là quan trọng. Dãy các xấp xỉ thập phân của $\sqrt 2$ hội tụ trong $\mathbb{R}$, nhưng nó không có giới hạn trong $\mathbb{Q}$, nên $\mathbb{Q}$ không đầy đủ. Theo @prop:cmpl-cauchy-bounded, một không gian là đầy đủ khi và chỉ khi các dãy Cauchy của nó cũng chính là các dãy hội tụ của nó.

Đường thẳng thực là đầy đủ. Đây là tiêu chuẩn Cauchy của N1 (@thm:cauchy-criterion), và N1 suy ra nó từ tiên đề đầy đủ (@def:reals-complete-field) bằng định lý Bolzano và Weierstrass. Chiều ngược lại cũng đúng: một trường sắp thứ tự có tính chất Archimedes trong đó mỗi dãy Cauchy đều hội tụ thì thỏa mãn tiên đề đầy đủ (@exr:cmpl-nested-intervals). Vậy với các số thực, tính đầy đủ theo nghĩa không gian mêtric chính là tính đầy đủ của N1. Một không gian rời rạc là đầy đủ, theo phần 2 của @ex:cmpl-cauchy-examples.

::: proposition prop:cmpl-rm-complete (Không gian $\mathbb{R}^m$ là đầy đủ)
Không gian $\mathbb{R}^m$ là đầy đủ với mỗi mêtric $d_1$, $d_2$ và $d_\infty$.
:::

::: proof
Ba mêtric có cùng các dãy Cauchy và cùng các dãy hội tụ, nên chỉ cần xét $d_\infty$. Cho $(x_n)$ là một dãy Cauchy đối với $d_\infty$, với các tọa độ $x_n = (x_{n,1}, \dots, x_{n,m})$. Với mỗi $k$ ta có $|x_{n,k} - x_{l,k}| \le d_\infty(x_n, x_l)$, nên các tọa độ thứ $k$ tạo thành một dãy Cauchy các số thực. Theo tiêu chuẩn Cauchy, nó có một giới hạn $y_k$. Đặt $y = (y_1, \dots, y_m)$. Cho $\varepsilon > 0$, với mỗi $k$ có một $N_k$ với $|x_{n,k} - y_k| < \varepsilon$ với $n \ge N_k$. Với $n \ge \max(N_1, \dots, N_m)$ ta được $d_\infty(x_n, y) < \varepsilon$. Vậy $x_n \to y$.
:::

::: lean prop:cmpl-rm-complete
:::

Phép lấy cực đại trên hữu hạn tọa độ là bước không còn đúng với các dãy, và @sec:cmpl-function-spaces xét các không gian dãy và không gian hàm bằng một lập luận khác.

## Các không gian con đóng

Nhiều không gian đầy đủ là tập con của một không gian đầy đủ lớn hơn. Định lý tiếp theo cho biết những tập con nào thừa hưởng tính chất này.

::: theorem thm:cmpl-closed-subspace (Các không gian con đầy đủ)
Cho $Y$ là một tập con của một không gian mêtric $X$, với mêtric cảm sinh.

1. Nếu $Y$ đầy đủ, thì $Y$ là một tập đóng của $X$.
2. Nếu $X$ đầy đủ và $Y$ là một tập đóng của $X$, thì $Y$ đầy đủ.

Vậy một tập con của một không gian đầy đủ là đầy đủ khi và chỉ khi nó đóng.
:::

::: proof
Với phần 1, cho $y_n \in Y$ và $y_n \to x$ trong $X$. Theo @prop:cmpl-cauchy-bounded, dãy $(y_n)$ là một dãy Cauchy. Các khoảng cách trong $Y$ là các khoảng cách trong $X$, nên nó là một dãy Cauchy của $Y$, và nó có một giới hạn $y \in Y$. Khi đó nó cũng hội tụ về $y$ trong $X$, và giới hạn trong $X$ là duy nhất, nên $x = y \in Y$. Theo @thm:mtop-closed-sequential, $Y$ đóng.

Với phần 2, cho $(y_n)$ là một dãy Cauchy của $Y$. Nó là một dãy Cauchy của $X$, nên nó có một giới hạn $x$ trong $X$. Vì $Y$ đóng, @thm:mtop-closed-sequential cho $x \in Y$. Vậy $(y_n)$ hội tụ trong $Y$.
:::

::: lean thm:cmpl-closed-subspace
:::

Phần 1 đúng trong mỗi không gian mêtric $X$, đầy đủ hay không. Nó nói rằng một không gian đầy đủ là đóng trong mỗi không gian chứa nó với cùng các khoảng cách. Phần 2 cho ta nhiều không gian đầy đủ cùng một lúc.

::: example ex:cmpl-complete-examples (Các không gian con đầy đủ và không đầy đủ)
1. Các tập $[a, b]$, $[0, \infty)$, $\mathbb{Z}$ và $\{0\} \cup \{ 1/n : n \ge 1 \}$ là các tập đóng của $\mathbb{R}$, nên chúng đầy đủ.
2. Các tập $(0, 1]$ và $\{ 1/n : n \ge 1 \}$ không đóng trong $\mathbb{R}$, nên chúng không đầy đủ. Dãy $1/n$ là một dãy Cauchy trong mỗi tập đó mà không có giới hạn ở đó.
3. Tập $\mathbb{Q}$ không đóng trong $\mathbb{R}$, và tập $\mathbb{R} \setminus \mathbb{Q}$ các số vô tỉ cũng không đóng. Không tập nào trong hai tập này đầy đủ với khoảng cách thông thường.
4. Hình cầu đóng đơn vị $\{ x : x_1^2 + \dots + x_m^2 \le 1 \}$ và mặt cầu $\{ x : x_1^2 + \dots + x_m^2 = 1 \}$ là các tập đóng của $\mathbb{R}^m$, nên chúng đầy đủ.
:::

## Tính đầy đủ không phải là một tính chất của các tập mở

Hai mêtric có cùng các tập mở không nhất thiết thống nhất về tính đầy đủ. Trên $\mathbb{R}$, mêtric $d(x, y) = |\arctan x - \arctan y|$ tương đương với mêtric thông thường. Mêtric thông thường làm cho $\mathbb{R}$ đầy đủ, còn với $d$ thì dãy $x_n = n$ là một dãy Cauchy không có giới hạn (phần 4 của @ex:cmpl-cauchy-examples). Theo chiều ngược lại, $(0, 1)$ không đầy đủ với mêtric thông thường, và @exr:cmpl-open-interval cho một mêtric tương đương trên $(0, 1)$ mà với nó khoảng này đầy đủ.

Vậy tính đầy đủ là một tính chất của mêtric, và các tập mở không quyết định nó. G1 gọi một tính chất chỉ phụ thuộc vào các tập mở là một tính chất tôpô, và tính đầy đủ không phải là một tính chất như vậy. Tuy nhiên, các mêtric so sánh được có cùng các dãy Cauchy và cùng các dãy hội tụ. Vậy nếu $d$ và $d'$ thỏa mãn @eq:ms-comparable, thì $X$ đầy đủ đối với $d$ khi và chỉ khi nó đầy đủ đối với $d'$.

::: check chk:cmpl-complete
1. Những tập con nào sau đây của $\mathbb{R}$ là đầy đủ: $[1, \infty)$, $\mathbb{N}$, $\{ 1 + 1/n : n \ge 1 \}$, $\mathbb{Q} \cap [0, 1]$?
2. Tập $\{ (x, y) : xy = 1 \}$ có đầy đủ với mêtric $d_2$ của mặt phẳng không? Còn hình tròn mở thì sao?
3. Cho $Y$ là một tập con hữu hạn của một không gian mêtric. Chứng minh theo hai cách rằng $Y$ đầy đủ.
:::
