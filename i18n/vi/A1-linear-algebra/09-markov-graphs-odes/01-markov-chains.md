---
title: Xích Markov
source: content/A1-linear-algebra/09-markov-graphs-odes/01-markov-chains.md
source_hash: "5320d095"
translator: agent
reviewed_by: ""
---

Một vùng gồm một thành phố và vùng ngoại ô của nó. Mỗi năm, 10% dân thành phố chuyển ra ngoại ô, và 20% dân ngoại ô chuyển vào thành phố. Những người còn lại ở yên. Nếu $c_k$ và $s_k$ là tỉ lệ dân số ở thành phố và ở ngoại ô trong năm $k$ thì
$$ \begin{bmatrix} c_{k+1} \\ s_{k+1} \end{bmatrix} = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix} \begin{bmatrix} c_k \\ s_k \end{bmatrix} . $$ {#eq:mk-city}
Cột 1 của ma trận cho biết dân thành phố đi đâu: 0.9 trong số họ ở lại và 0.1 chuyển đi. Cột 2 cho biết điều tương tự với vùng ngoại ô. Bắt đầu với toàn bộ dân số ở thành phố, $(c_0, s_0) = (1, 0)$. Khi đó các tỉ lệ lần lượt là $(0.9, 0.1)$, $(0.83, 0.17)$, $(0.781, 0.219)$, và chúng tiến tới $(\tfrac23, \tfrac13)$. Vì sao lại là những số này, và có phải từ mọi điểm xuất phát ta đều được chúng không? Mục này trả lời bằng các trị riêng của ma trận.

## Ma trận ngẫu nhiên

Các phần tử trong mỗi cột của ma trận ở @eq:mk-city đều không âm và có tổng bằng 1, vì mỗi người đều đi tới một nơi nào đó. Một vectơ tỉ lệ cũng có hai tính chất này.

::: definition def:stochastic-matrix (Ma trận ngẫu nhiên)
Một [vectơ xác suất]{.idx} là một vectơ trong $\mathbb{R}^n$ có các thành phần không âm và có tổng bằng 1. Một **ma trận ngẫu nhiên**, hay ma trận Markov, là một ma trận $P$ cỡ $n \times n$ có các cột là vectơ xác suất: $p_{ij} \ge 0$ với mọi $i, j$, và $p_{1j} + \dots + p_{nj} = 1$ với mỗi $j$.
:::

::: lean def:stochastic-matrix
:::

Hãy hình dung $n$ trạng thái, đánh số $1, \dots, n$: các địa điểm, các kiểu thời tiết, các trang web. Phần tử $p_{ij}$ là xác suất chuyển từ trạng thái $j$ sang trạng thái $i$ trong một bước. Một **xích Markov** là dãy các vectơ xác suất $\mathbf{x}_0, \mathbf{x}_1, \mathbf{x}_2, \dots$ với
$$ \mathbf{x}_{k+1} = P\mathbf{x}_k , \qquad \text{do đó} \qquad \mathbf{x}_k = P^k\mathbf{x}_0 . $$ {#eq:mk-chain}
Thành phần thứ $i$ của $\mathbf{x}_k$ là xác suất để quá trình ở trạng thái $i$ sau $k$ bước. Nó cũng là tỉ lệ của một quần thể lớn ở trạng thái $i$, khi mỗi cá thể di chuyển độc lập với nhau theo các xác suất của $P$.

Đặt $\mathbf{1} = (1, 1, \dots, 1)$. Tổng các thành phần của $\mathbf{x}$ là $\mathbf{1} \cdot \mathbf{x}$, và tổng mỗi cột của $P$ bằng 1 khi và chỉ khi $\mathbf{1}^{\mathsf T}P = \mathbf{1}^{\mathsf T}$. Nhiều sách xác suất dùng ma trận chuyển vị: họ đặt các xác suất chuyển đi từ trạng thái $i$ vào hàng $i$ và nhân vectơ hàng ở bên phải. Hai cách viết mô tả cùng những xích như nhau. Cuốn sách này dùng cột, để $P$ tác động từ bên trái, như mọi ma trận khác của tập sách.

::: proposition prop:mk-probability (Xích luôn là vectơ xác suất)
Nếu $P$ là một ma trận ngẫu nhiên và $\mathbf{x}$ là một vectơ xác suất thì $P\mathbf{x}$ là một vectơ xác suất. Tích của hai ma trận ngẫu nhiên là ma trận ngẫu nhiên, nên mỗi lũy thừa $P^k$ là ma trận ngẫu nhiên.
:::

::: proof
Các thành phần của $P\mathbf{x}$ là tổng của các tích những số không âm, nên chúng không âm. Tổng của chúng là $\mathbf{1}^{\mathsf T}P\mathbf{x} = \mathbf{1}^{\mathsf T}\mathbf{x} = 1$. Với hai ma trận ngẫu nhiên $P$ và $Q$, mỗi cột của $PQ$ là $P$ nhân với một cột của $Q$, nên là một vectơ xác suất theo phần đầu. Quy nạp theo $k$ cho khẳng định với $P^k$.
:::

::: lean prop:mk-probability
:::

::: example ex:mk-city (Thành phố và ngoại ô)
Ma trận $P$ của @eq:mk-city có vết 1.7 và định thức $0.72 - 0.02 = 0.7$. Đa thức đặc trưng của nó là $\lambda^2 - 1.7\lambda + 0.7 = (\lambda - 1)(\lambda - 0.7)$. Với $\lambda = 1$, không gian null của $P - I = \begin{bmatrix} -0.1 & 0.2 \\ 0.1 & -0.2 \end{bmatrix}$ được sinh bởi $(2, 1)$, và với $\lambda = 0.7$, không gian null của $P - 0.7I$ được sinh bởi $(1, -1)$. Điểm xuất phát là
$$ \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac13 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + \frac13 \begin{bmatrix} 1 \\ -1 \end{bmatrix}, \qquad \text{nên} \qquad \mathbf{x}_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{0.7^k}{3} \begin{bmatrix} 1 \\ -1 \end{bmatrix} $$
theo @eq:eig-recurrence. Số hạng thứ hai co lại theo hệ số 0.7 mỗi năm. Sau 10 năm, nó bằng $0.028 \cdot (1, -1)/3$, và thành phố chiếm 67.6% dân số. Giới hạn $(\tfrac23, \tfrac13)$ không phụ thuộc vào điểm xuất phát: mỗi vectơ xác suất bằng $\tfrac13(2, 1)$ cộng một bội của $(1, -1)$, vì các thành phần của $(1, -1)$ có tổng bằng 0.
:::

## Trị riêng 1

Trong @ex:mk-city, một trị riêng bằng 1 và trị riêng kia có độ lớn nhỏ hơn. Mọi ma trận ngẫu nhiên đều tuân theo quy luật này.

::: theorem thm:stochastic-eigenvalue (Các trị riêng của một ma trận ngẫu nhiên)
Cho $P$ là một ma trận ngẫu nhiên cỡ $n \times n$. Khi đó 1 là một trị riêng của $P$, và mỗi trị riêng $\lambda$ của $P$, thực hay phức, đều thỏa $|\lambda| \le 1$.
:::

::: proof
Tổng các hàng của $P - I$ là hàng không, vì $\mathbf{1}^{\mathsf T}(P - I) = \mathbf{1}^{\mathsf T} - \mathbf{1}^{\mathsf T}$. Vậy các hàng của $P - I$ phụ thuộc tuyến tính, $P - I$ suy biến, và 1 là một trị riêng theo @thm:eigenvalue-root.

Giả sử $P\mathbf{v} = \lambda\mathbf{v}$ với $\mathbf{v} \ne \mathbf{0}$, trong đó các thành phần là số phức nếu $\lambda$ không thực. Với mỗi $i$, bất đẳng thức tam giác cho số phức cho
$$ |\lambda|\,|v_i| = \Bigl| \sum_j p_{ij}v_j \Bigr| \le \sum_j p_{ij}|v_j| . $$
Cộng các bất đẳng thức này theo $i$. Các tổng cột $\sum_i p_{ij}$ bằng 1, nên tổng các vế phải bằng $\sum_j |v_j|$, và $|\lambda| \sum_i |v_i| \le \sum_j |v_j|$. Tổng $\sum_j |v_j|$ dương, nên $|\lambda| \le 1$.
:::

::: lean thm:stochastic-eigenvalue
:::

Chứng minh phần đầu tìm ra trị riêng 1 mà không cần đến vectơ riêng của nó. Vectơ riêng của $P^{\mathsf T}$ thì dễ thấy: $P^{\mathsf T}\mathbf{1} = \mathbf{1}$. Vectơ riêng của chính $P$ mới là vectơ đáng quan tâm.

::: definition def:steady-state (Trạng thái dừng)
Một **trạng thái dừng** của ma trận ngẫu nhiên $P$ là một vectơ xác suất $\mathbf{q}$ với $P\mathbf{q} = \mathbf{q}$.
:::

::: lean def:steady-state
:::

Một trạng thái dừng là một vectơ riêng ứng với trị riêng 1, được co giãn để các thành phần có tổng bằng 1. Nếu xích bắt đầu tại $\mathbf{q}$ thì nó ở yên tại đó. Để tìm $\mathbf{q}$, ta giải $(P - I)\mathbf{q} = \mathbf{0}$ rồi chia nghiệm cho tổng các thành phần của nó. Cách này dùng được khi các thành phần của nghiệm cùng dấu, và định lý Perron dưới đây cho biết khi nào điều đó xảy ra. Mỗi ma trận ngẫu nhiên có ít nhất một trạng thái dừng, nhưng chứng minh điều này cần nhiều hơn những gì chương này có, và tập A2 sẽ trình bày nó.

::: example ex:mk-weather (Nắng, mây và mưa)
Một mô hình thời tiết đơn giản có ba trạng thái: nắng, nhiều mây và mưa. Sau một ngày nắng, ngày hôm sau nắng, nhiều mây hay mưa với các xác suất 0.7, 0.2 và 0.1. Sau một ngày nhiều mây, các xác suất là 0.3, 0.6 và 0.1, còn sau một ngày mưa là 0.3, 0.2 và 0.5. Đây là các cột của
$$ P = \begin{bmatrix} 0.7 & 0.3 & 0.3 \\ 0.2 & 0.6 & 0.2 \\ 0.1 & 0.1 & 0.5 \end{bmatrix} . $$
@fig:markov-weather vẽ xích này. Rút gọn hàng $P - I$ cho thấy không gian null được sinh bởi $(3, 2, 1)$, nên trạng thái dừng là $\mathbf{q} = (\tfrac12, \tfrac13, \tfrac16)$. Về lâu dài, một nửa số ngày có nắng và cứ sáu ngày có một ngày mưa. Ở đây $P - 0.4I$ có ba cột bằng nhau $(0.3, 0.2, 0.1) = 0.6\mathbf{q}$, nên $P = 0.4I + 0.6\,\mathbf{q}\mathbf{1}^{\mathsf T}$. Với một vectơ xác suất $\mathbf{x}$, điều này cho $P\mathbf{x} = 0.4\mathbf{x} + 0.6\mathbf{q}$, và do đó $P\mathbf{x} - \mathbf{q} = 0.4(\mathbf{x} - \mathbf{q})$. Mỗi ngày, khoảng cách tới trạng thái dừng co lại theo hệ số 0.4, cũng là một trị riêng kép của $P$. @fig:markov-convergence cho thấy các trạng thái.
:::

::: figure fig:markov-weather {fig=a1-markov-weather width=0.6}
Xích thời tiết của @ex:mk-weather. Mỗi mũi tên từ trạng thái $j$ tới trạng thái $i$ mang xác suất $p_{ij}$, và mỗi vòng lặp mang xác suất để ngày hôm sau có cùng kiểu thời tiết. Các xác suất trên những mũi tên rời khỏi một trạng thái có tổng bằng 1.
:::

::: figure fig:markov-convergence {fig=a1-markov-convergence width=0.6}
Các vectơ xác suất của $\mathbb{R}^3$ lấp đầy một tam giác có các đỉnh $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$, ở đây được vẽ trải phẳng. Từ mỗi đỉnh, các trạng thái $\mathbf{x}_k = P^k\mathbf{x}_0$ của xích thời tiết đi theo một đường thẳng tới trạng thái dừng $\mathbf{q} = (\tfrac12, \tfrac13, \tfrac16)$, và mỗi bước đi hết 60% quãng đường còn lại.
:::

## Sự hội tụ

Xích của @ex:mk-weather hội tụ tới $\mathbf{q}$ từ mọi điểm xuất phát, và xích của @ex:mk-city cũng vậy. Không phải xích nào cũng thế.

::: example ex:mk-non-convergent (Hai xích không lắng lại)
Ma trận $P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ hoán đổi hai trạng thái. Nó là ma trận ngẫu nhiên, với các trị riêng 1 và $-1$. Từ $(1, 0)$, xích nhảy sang $(0, 1)$, quay lại $(1, 0)$, và không bao giờ hội tụ, dù $(\tfrac12, \tfrac12)$ là một trạng thái dừng. Ma trận đơn vị $I$ cũng là ma trận ngẫu nhiên. Mỗi vectơ xác suất đều là một trạng thái dừng của $I$, nên trạng thái dừng không duy nhất. Trong xích thứ nhất, một trị riêng khác 1 có độ lớn bằng 1. Trong xích thứ hai, trị riêng 1 có không gian riêng số chiều 2.
:::

Cả hai xích đều có những số 0 không bao giờ mất đi: không có lũy thừa nào của hai ma trận này có mọi phần tử dương. Các phần tử dương loại trừ cả hai kiểu thất bại đó.

::: definition def:regular-chain (Xích chính quy)
Một ma trận ngẫu nhiên $P$ là chính quy nếu có một lũy thừa $P^m$ có mọi phần tử dương. Khi đó xích Markov của nó là một **xích chính quy**.
:::

::: lean def:regular-chain
:::

Trong một xích chính quy, từ mỗi trạng thái có thể đi tới mỗi trạng thái trong đúng $m$ bước với xác suất dương. Xích thời tiết chính quy với $m = 1$. Xích của $\begin{bmatrix} 0.5 & 1 \\ 0.5 & 0 \end{bmatrix}$ chính quy với $m = 2$, vì bình phương của nó, $\begin{bmatrix} 0.75 & 0.5 \\ 0.25 & 0.5 \end{bmatrix}$, có mọi phần tử dương.

::: theorem thm:perron-positive (Định lý Perron cho ma trận ngẫu nhiên)
Cho $P$ là một ma trận ngẫu nhiên có mọi phần tử dương. Khi đó:

1. $P$ có đúng một trạng thái dừng $\mathbf{q}$, và mọi thành phần của $\mathbf{q}$ đều dương;
2. mỗi trị riêng $\lambda \ne 1$ của $P$ thỏa $|\lambda| < 1$, và trị riêng 1 có bội đại số bằng 1;
3. với mỗi vectơ xác suất $\mathbf{x}$, các vectơ $P^k\mathbf{x}$ hội tụ tới $\mathbf{q}$ khi $k \to \infty$.
:::

::: lean thm:perron-positive
:::

Oskar Perron đã chứng minh một định lý mạnh hơn cho mọi ma trận có các phần tử dương [@perron1907]. Ở đây ta phát biểu định lý và sử dụng nó; tập A2 chứng minh nó trong chương về ma trận không âm. Định lý cũng đúng cho một xích chính quy: chỉ cần áp dụng nó cho $P^m$, ma trận có các phần tử dương. Với $P$ chéo hóa được, ta có thể suy ra phần 3 từ phần 2, như trong @ex:mk-city. Viết $\mathbf{x} = c_1\mathbf{q} + c_2\mathbf{v}_2 + \dots + c_n\mathbf{v}_n$ trong một cơ sở gồm các vectơ riêng. Khi đó
$$ P^k\mathbf{x} = c_1\mathbf{q} + c_2\lambda_2^k\mathbf{v}_2 + \dots + c_n\lambda_n^k\mathbf{v}_n , $$ {#eq:mk-expansion}
và mỗi $\lambda_i^k \to 0$ với $i \ge 2$, vì $|\lambda_i| < 1$. Giới hạn $c_1\mathbf{q}$ là một vectơ xác suất, vì mỗi $P^k\mathbf{x}$ đều là vectơ xác suất, nên $c_1 = 1$. @eq:mk-expansion còn cho thấy nhiều hơn: sai số co lại như $|\lambda_2|^k$, trong đó $\lambda_2$ là trị riêng có độ lớn lớn thứ hai.

::: example ex:mk-two-state (Mọi xích $2 \times 2$)
Mỗi ma trận ngẫu nhiên cỡ $2 \times 2$ có dạng $P = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$ với $0 \le a, b \le 1$. Vết của nó là $2 - a - b$ và định thức là $1 - a - b$, nên các trị riêng là 1 và $1 - a - b$. Nếu $a + b > 0$ thì trạng thái dừng là $\mathbf{q} = (b, a)/(a + b)$, và $\mathbf{x}_k - \mathbf{q} = (1 - a - b)^k(\mathbf{x}_0 - \mathbf{q})$. Xích hội tụ từ mọi điểm xuất phát khi và chỉ khi $|1 - a - b| < 1$, tức là trừ khi $a = b = 0$ (ma trận đơn vị) hoặc $a = b = 1$ (phép hoán đổi của @ex:mk-non-convergent).
:::

## Tính trạng thái dừng

Với một ma trận nhỏ, ta giải $(P - I)\mathbf{q} = \mathbf{0}$ bằng phép khử. Với một ma trận lớn, ta lặp chính xích đó. Đây là phương pháp lũy thừa của @sec:power-method, nhưng không cần chia lại cho một hệ số, vì mỗi $\mathbf{x}_k$ đã là một vectơ xác suất.

::: algorithm alg:markov-iterate (Lặp một xích Markov)
1. bắt đầu với một vectơ xác suất $\mathbf{x}$, chẳng hạn $\mathbf{x} = \mathbf{1}/n$
2. lặp lại:
3. $\quad \mathbf{y} \gets P\mathbf{x}$
4. $\quad$ nếu $\sum_i |y_i - x_i| \le \varepsilon$ thì trả về $\mathbf{y}$
5. $\quad \mathbf{x} \gets \mathbf{y}$
:::

```go file=examples/A1/markov/markov.go region=iterate
for k := 1; k <= max; k++ {
    y := Step(p, x) // the state of the next step
    if Distance(x, y) <= tol {
        return y, k
    }
    x = y
}
return x, max
```

Với một xích chính quy, @eq:mk-expansion cho thấy sau mỗi bước sai số co lại theo hệ số khoảng $|\lambda_2|$. Phương pháp cần khoảng $\log \varepsilon / \log |\lambda_2|$ bước. Với xích thời tiết, $\varepsilon = 10^{-10}$ và $|\lambda_2| = 0.4$, con số đó là 26 bước. Mỗi bước tốn một phép nhân với $P$, và với $P$ thưa thì phép nhân này rẻ.

::: pitfall pit:mk-rows (Hàng hay cột)
Trong cuốn sách này, tổng mỗi cột của $P$ bằng 1 và $P$ tác động lên các vectơ cột. Nếu một bảng ghi các xác suất chuyển đi khỏi mỗi trạng thái theo hàng, hãy lấy chuyển vị của nó trước khi dùng các công thức của mục này. Một ma trận có tổng mỗi hàng và tổng mỗi cột đều bằng 1, như $\begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}$, che giấu sự khác biệt này.
:::

::: pitfall pit:mk-scale (Co giãn vectơ riêng)
Một chương trình trả về một vectơ riêng ứng với trị riêng 1 có độ dài 1, hoặc mang dấu âm. Cả hai đều không phải trạng thái dừng. Hãy chia vectơ đó cho tổng các thành phần của nó.
:::

::: check chk:mk-chains
1. Ma trận $\begin{bmatrix} 0.5 & 0.4 \\ 0.5 & 0.4 \end{bmatrix}$ có phải ma trận ngẫu nhiên không? Còn $\begin{bmatrix} 0.6 & 0.3 \\ 0.4 & 0.7 \end{bmatrix}$ thì sao? Hãy tìm trạng thái dừng của ma trận ngẫu nhiên trong hai ma trận đó.
2. Một ma trận ngẫu nhiên cỡ $3 \times 3$ có các trị riêng 1, 0.5 và $-0.9$. Xích cần khoảng bao nhiêu bước để đến cách trạng thái dừng không quá $10^{-6}$?
3. Vì sao một ma trận ngẫu nhiên không thể có trị riêng 2?
:::
