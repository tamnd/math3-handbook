---
title: Tổng ngẫu nhiên và đẳng thức Wald
source: content/P1-probability/08-conditional-expectation/07-ce-random-sums.md
source_hash: "7d75b498"
translator: agent
reviewed_by: ""
---

Một công ty bảo hiểm nhận $N$ yêu cầu bồi thường trong một năm, và các yêu cầu có giá trị $X_1, X_2, \dots$ tính bằng euro. Tổng số tiền mà công ty phải trả là
$$ S = X_1 + X_2 + \cdots + X_N , $$
một tổng có số số hạng ngẫu nhiên gồm các số hạng ngẫu nhiên, và $S = 0$ khi $N = 0$. Con xúc xắc và các đồng xu ở phần mở đầu là một tổng loại này: $H$ là tổng của $N$ hàm chỉ thị của mặt ngửa. @fig:ce-random-sum cho thấy sáu ván chơi và phân phối của $H$.

::: figure fig:ce-random-sum {fig=p1-random-sum width=1}
Một tổng có số số hạng ngẫu nhiên. (a) Sáu ván chơi con xúc xắc và các đồng xu: mỗi hàng có $N$ lần tung, một ô vuông tô đặc cho một lần mặt ngửa, và tổng $H$ ở bên phải. (b) Phân phối của $H$, $\mathbb{P}(H = h) = \frac16 \sum_{n=1}^{6} \binom{n}{h} 2^{-n}$, với kỳ vọng $\frac74$ được đánh dấu bằng một tam giác.
:::

Nếu $N$ là một số cố định $n$, kỳ vọng sẽ là $n\mu$, trong đó $\mu$ là kỳ vọng của một số hạng. Khi $N$ ngẫu nhiên nhưng độc lập với các số hạng, hãy lấy điều kiện theo nó. Khi biết $N = n$, tổng là $X_1 + \cdots + X_n$, nên kỳ vọng có điều kiện của nó là $n\mu$. Khi đó quy tắc tháp cho $\mathbb{E}[S] = \mathbb{E}[N\mu] = \mathbb{E}[N] \, \mu$: số số hạng trung bình nhân với kỳ vọng của một số hạng. Abraham Wald đã chứng minh quy tắc này năm 1944, ở một dạng mạnh hơn mà ta bàn ở dưới [@wald1944].

## Đẳng thức Wald

::: theorem thm:wald-identity (Đẳng thức Wald)
Cho $X_1, X_2, \dots$ là các biến ngẫu nhiên độc lập có cùng một phân phối và kỳ vọng $\mu$, và cho $N$ là một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \dots\}$ với $\mathbb{E}[N] < \infty$, độc lập với dãy $X_1, X_2, \dots$. Đặt $S = X_1 + \cdots + X_N$. Khi đó
$$ \mathbb{E}[S] = \mathbb{E}[N] \, \mu . $$
Nếu thêm $\operatorname{Var}(X_1) = \sigma^2 < \infty$ và $\mathbb{E}[N^2] < \infty$ thì
$$ \operatorname{Var}(S) = \mathbb{E}[N] \, \sigma^2 + \mu^2 \operatorname{Var}(N) . $$
:::

::: proof
Ta chứng minh khi các $X_i$ rời rạc; khi đó $S$ rời rạc, và các công cụ của Mục 1 đến 4 áp dụng được cho cặp $(N, S)$. Trường hợp tổng quát cần quy tắc tháp cho $N$ rời rạc và $S$ khả tích bất kỳ, điều này được suy ra theo cùng cách từ tích phân tổng quát của N6.

Cố định $n$ với $\mathbb{P}(N = n) > 0$. Biến cố $\{N = n\}$ độc lập với $(X_1, \dots, X_n)$, nên
$$ \mathbb{P}(S = s \mid N = n) = \frac{\mathbb{P}(N = n, \, X_1 + \cdots + X_n = s)}{\mathbb{P}(N = n)} = \mathbb{P}(X_1 + \cdots + X_n = s) . $$
Khi biết $N = n$, tổng $S$ có phân phối của $S_n = X_1 + \cdots + X_n$. Do đó $\mathbb{E}[S \mid N = n] = n\mu$ theo @thm:linearity-expectation, và tương tự $\mathbb{E}\big[\sum_{i \le N} |X_i| \bigm| N = n\big] = n \, \mathbb{E}[|X_1|]$.

Quy tắc tháp cần $\mathbb{E}[|S|] < \infty$. Với biến không âm $T = \sum_{i \le N} |X_i|$, chứng minh của @thm:tower-rule vẫn chạy mà không cần điều kiện nào, vì một chuỗi kép các số hạng không âm có thể cộng theo thứ tự bất kỳ. Vậy $\mathbb{E}[T] = \sum_n n \, \mathbb{E}[|X_1|] \, \mathbb{P}(N = n) = \mathbb{E}[N] \, \mathbb{E}[|X_1|] < \infty$. Vì $|S| \le T$, biến $S$ có kỳ vọng, và quy tắc tháp cho $\mathbb{E}[S] = \mathbb{E}[\mathbb{E}[S \mid N]] = \mathbb{E}[N\mu] = \mathbb{E}[N] \, \mu$.

Với phương sai, khi biết $N = n$, tổng có phương sai $n\sigma^2$, vì phương sai của các biến độc lập cộng lại được (@thm:variance-of-sum). Vậy $\mathbb{E}[S^2 \mid N = n] = n\sigma^2 + n^2\mu^2$, và cùng lập luận với các số hạng không âm cho $\mathbb{E}[S^2] = \mathbb{E}[N] \sigma^2 + \mu^2 \mathbb{E}[N^2] < \infty$. Giờ @thm:total-variance với $\mathbb{E}[S \mid N] = N\mu$ và $\operatorname{Var}(S \mid N) = N\sigma^2$ cho
$$ \operatorname{Var}(S) = \mathbb{E}[N\sigma^2] + \operatorname{Var}(N\mu) = \mathbb{E}[N] \, \sigma^2 + \mu^2 \operatorname{Var}(N) . $$
:::

::: lean thm:wald-identity
:::

Phương sai lại có hai phần. Phần thứ nhất, $\mathbb{E}[N] \sigma^2$, là nhiễu của các số hạng. Phần thứ hai, $\mu^2 \operatorname{Var}(N)$, đến từ số số hạng không chắc chắn. Với con xúc xắc và các đồng xu, $\mu = \frac12$, $\sigma^2 = \frac14$, $\mathbb{E}[N] = \frac72$ và $\operatorname{Var}(N) = \frac{35}{12}$, nên $\operatorname{Var}(H) = \frac78 + \frac{35}{48} = \frac{77}{48}$, như ở Mục 4.

::: example ex:ce-wald-examples (Các tổng ngẫu nhiên)
1. Một công ty bảo hiểm dự kiến $\mathbb{E}[N] = 200$ yêu cầu bồi thường với phương sai $\operatorname{Var}(N) = 200$, như với một số đếm Poisson (@def:poisson). Các yêu cầu có kỳ vọng 1000 euro và độ lệch chuẩn 1500 euro. Khi đó $\mathbb{E}[S] = 200\,000$ euro và $\operatorname{Var}(S) = 200 \cdot 1500^2 + 1000^2 \cdot 200 = 6.5 \cdot 10^8$, một độ lệch chuẩn khoảng $25\,500$ euro.
2. Một con gà mái đẻ $N$ quả trứng, và mỗi quả nở với xác suất $p$, một cách độc lập. Với số gà con nở ra $K = \mathbf{1}_1 + \cdots + \mathbf{1}_N$, ta được $\mathbb{E}[K] = p \, \mathbb{E}[N]$ và $\operatorname{Var}(K) = p(1 - p) \, \mathbb{E}[N] + p^2 \operatorname{Var}(N)$. Với $N$ có phân phối Poisson với kỳ vọng $\lambda$, cả hai đều bằng $p\lambda$; @exr:ce-poisson-split chỉ ra rằng khi đó $K$ có phân phối Poisson với kỳ vọng $p\lambda$.
:::

## Khi số đếm nhìn vào các số hạng

Trong nhiều ứng dụng, $N$ không độc lập với các số hạng. Một người chơi chơi cho đến khi một quy tắc bảo dừng, và quy tắc đó nhìn vào các kết quả đến lúc ấy. Định lý gốc của Wald bao gồm trường hợp này. Gọi $N$ là một thời điểm dừng khi, với mỗi $n$, biến cố $\{N = n\}$ được quyết định bởi $X_1, \dots, X_n$: bạn biết khi nào dừng mà không cần nhìn vào tương lai. Wald đã chỉ ra rằng $\mathbb{E}[S] = \mathbb{E}[N] \, \mu$ vẫn đúng với một thời điểm dừng $N$ có $\mathbb{E}[N] < \infty$ [@wald1944]. Ý tưởng là viết $S = \sum_{i \ge 1} X_i \mathbf{1}_{\{N \ge i\}}$. Biến cố $\{N \ge i\}$ là phần bù của $\{N \le i - 1\}$, nên nó được quyết định bởi $X_1, \dots, X_{i-1}$, và nó độc lập với $X_i$. Do đó mỗi số hạng có kỳ vọng $\mu \, \mathbb{P}(N \ge i)$, và công thức đuôi (@prop:tail-formula) cộng chúng lại thành $\mu \, \mathbb{E}[N]$. @exr:ce-wald-proof yêu cầu bạn hoàn thành chứng minh khi $N$ bị chặn.

::: example ex:ce-wald-stopping (Gieo cho đến lần ra mặt sáu đầu tiên)
Gieo một con xúc xắc cân đối cho đến lần ra 6 đầu tiên, và cho $S$ là tổng của mọi lần gieo, kể cả số 6. Số lần gieo $N$ là một thời điểm dừng với $\mathbb{E}[N] = 6$, nên $\mathbb{E}[S] = 6 \cdot 3.5 = 21$. Một phép kiểm tra: $N - 1$ lần gieo trước số 6 phân phối đều trên $\{1, \dots, 5\}$ với kỳ vọng 3, nên $\mathbb{E}[S] = 3 \cdot 5 + 6 = 21$.
:::

Một hệ quả liên quan đến các trò chơi công bằng. Nếu mỗi vòng của một trò chơi có tiền thắng trung bình $\mu = 0$ thì không quy tắc dừng nào với $\mathbb{E}[N] < \infty$ cho tiền thắng trung bình dương: $\mathbb{E}[S] = \mathbb{E}[N] \cdot 0 = 0$. Quy tắc “dừng khi bạn đang thắng” thất bại vì thời gian cho đến khi bạn đang thắng có kỳ vọng vô hạn.

Đây là một phản ví dụ. Cho $X_1, X_2, \dots$ là các bit cân đối độc lập với $\mathbb{P}(X_i = 1) = \mathbb{P}(X_i = 0) = \frac12$, và cho $N = 2$ nếu $X_2 = 1$ và $N = 1$ trong trường hợp ngược lại. $N$ này nhìn trước: để quyết định có dừng sau bit thứ nhất hay không, nó đọc bit thứ hai. Khi đó $S = X_1 + X_2$ trong cả hai trường hợp, nên $\mathbb{E}[S] = 1$. Nhưng $\mathbb{E}[N] \, \mu = \frac32 \cdot \frac12 = \frac34$. Đẳng thức không đúng.

::: pitfall pit:ce-wald-independence (Kiểm tra N phụ thuộc vào các số hạng thế nào)
Đẳng thức Wald cần $N$ độc lập với các số hạng, hoặc là một thời điểm dừng, và $\mathbb{E}[N] < \infty$. Đừng dùng $\mathbb{E}[S] = \mathbb{E}[N] \mu$ cho một số đếm nhìn vào các số hạng tương lai, như trong phản ví dụ. Và công thức cho phương sai cần $N$ độc lập với các số hạng: với một thời điểm dừng, nó có thể sai (@exr:ce-random-sum-variance).
:::

::: check chk:ce-random-sums
1. Một chiếc xe buýt chở $N$ hành khách, với $\mathbb{E}[N] = 30$ và $\operatorname{Var}(N) = 25$, và mỗi người trả 2 euro. Hãy tìm kỳ vọng và phương sai của số tiền thu được. Nếu mỗi hành khách trả 2 hoặc 3 euro với xác suất $\frac12$ mỗi mức, độc lập với những người còn lại, thì sao?
2. Tung một đồng xu cân đối cho đến lần mặt ngửa đầu tiên, và cho $S$ là số lần mặt sấp. Hãy dùng đẳng thức Wald với $X_i$ là hàm chỉ thị của mặt sấp ở lần tung thứ $i$.
3. Cho $N$ là lần tung ngay trước lần mặt ngửa đầu tiên. Vì sao $N$ không phải là một thời điểm dừng?
:::
