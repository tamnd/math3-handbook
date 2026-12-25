---
title: Độ liên thông đại số
source: content/D3-graph-theory/10-graphs-and-matrices/07-gmx-algebraic-connectivity.md
source_hash: "fe1584f0"
translator: agent
reviewed_by: ""
---

Trị riêng Laplace $\mu_1$ luôn bằng 0, và $\mu_2 > 0$ đúng khi $G$ liên thông. M. Fiedler nhận thấy độ lớn của $\mu_2$ đo mức độ liên thông của $G$ [@fiedler1973]. Vectơ riêng của nó tìm ra một chỗ tốt để cắt đồ thị làm hai.

## Trị riêng Laplace thứ hai

::: definition def:gmx-algebraic-connectivity (Độ liên thông đại số)
**Độ liên thông đại số** của một đồ thị $G$ là trị riêng Laplace nhỏ thứ hai $\mu_2$ của nó. Một **vectơ Fiedler** của $G$ là một vectơ riêng của $L$ ứng với $\mu_2$.
:::

::: lean def:gmx-algebraic-connectivity
:::

Theo @thm:laplacian-components, bội của trị riêng 0 của $L$ là số thành phần liên thông của $G$. Vậy $\mu_2 > 0$ khi và chỉ khi $G$ liên thông. Vectơ $\mathbf{1}$ là một vectơ riêng ứng với $\mu_1 = 0$, nên ta có thể lấy $\mathbf{1}/\sqrt n$ làm vectơ đầu tiên của một cơ sở trực chuẩn gồm các vectơ riêng của $L$. Các vectơ còn lại sinh ra không gian các vectơ trực giao với $\mathbf{1}$. Như trong @eq:gmx-rayleigh-sum, với thứ tự các trị riêng đảo ngược, ta được
$$ \mu_2 = \min \left\{ \frac{\sum_{ij \in E} (x_i - x_j)^2}{\sum_i x_i^2} : \mathbf{x} \ne \mathbf{0}, \ \sum_i x_i = 0 \right\} , $$ {#eq:gmx-fiedler-min}
và giá trị nhỏ nhất đạt được đúng tại các vectơ Fiedler. Một vectơ $\mathbf{x}$ trực giao với $\mathbf{1}$ đặt các đỉnh lên một đường thẳng, và thương nhỏ khi các cạnh ngắn so với độ trải của các đỉnh.

Một số giá trị của $\mu_2$ suy ra từ @prop:gmx-spectra-examples, vì $\mu_i = k - \lambda_i$ với một đồ thị $k$-chính quy:

- $K_n$ có $\mu_2 = n$;
- khối lập phương $Q_d$ và đồ thị Petersen có $\mu_2 = 2$;
- chu trình $C_n$ có $\mu_2 = 2 - 2\cos(2\pi/n)$;
- hình sao $K_{1,n-1}$ có phổ Laplace gồm $0$, $1$ với bội $n - 2$, và $n$, nên $\mu_2 = 1$.

Đường đi $P_n$ không chính quy. Các trị riêng Laplace của nó là $2 - 2\cos(\pi j/n)$ với $j = 0, \dots, n - 1$, với các vectơ riêng $x_v = \cos((2v - 1)\pi j/(2n))$. Để kiểm tra điều này, đặt $x_0 = x_1$ và $x_{n+1} = x_n$; khi đó phương trình tại một đầu mút trở thành phương trình tại một đỉnh trong. Vậy $\mu_2(P_n) = 2 - 2\cos(\pi/n)$, xấp xỉ $\pi^2/n^2$.

## Độ liên thông đại số và độ liên thông

::: theorem thm:gmx-fiedler (Cận Fiedler) {lean="none: needs the algebraic connectivity and the vertex connectivity; the proof is long"}
Nếu $G$ không phải là một đồ thị đầy đủ, thì $\mu_2 \le \kappa(G)$.
:::

::: proof
Cho $S$ là một tập tách có $\kappa(G)$ đỉnh, và chia $V - S$ thành hai tập khác rỗng $X$ và $Y$ không có cạnh nào giữa chúng. Đặt $\mathbf{x}$ bằng $|Y|$ trên $X$, bằng $-|X|$ trên $Y$ và bằng 0 trên $S$. Khi đó $\sum_i x_i = |X||Y| - |Y||X| = 0$. Trong @eq:gmx-fiedler-min, chỉ các cạnh từ $X$ tới $S$ và từ $Y$ tới $S$ đóng góp vào tử số. Có nhiều nhất $|X||S|$ và $|Y||S|$ cạnh như vậy, nên
$$ \sum_{ij \in E} (x_i - x_j)^2 \le |S| \big( |X||Y|^2 + |Y||X|^2 \big) = |S| \sum_i x_i^2 . $$
:::

Cùng với bất đẳng thức Whitney (@thm:kcon-whitney-inequality), mọi đồ thị không đầy đủ có $\mu_2 \le \kappa \le \kappa' \le \delta$. Hình sao có $\mu_2 = \kappa = 1$, nên cận này là đúng bằng. Chu trình $C_n$ có $\kappa = 2$ và $\mu_2 \to 0$, nên $\mu_2$ có thể nhỏ hơn $\kappa$ rất nhiều.

## Cắt một đồ thị làm hai

Với một tập đỉnh $X$, đặt $e(X, \bar X)$ là số cạnh từ $X$ tới phần bù của nó. Số đẳng chu là
$$ h(G) = \min \left\{ \frac{e(X, \bar X)}{|X|} : 0 < |X| \le n/2 \right\} . $$
Một $h(G)$ nhỏ nghĩa là có một lát cắt nhỏ tách ra một phần lớn, tức một chỗ thắt cổ chai. [Bất đẳng thức Cheeger rời rạc]{.idx} so sánh $h(G)$ với $\mu_2$.

::: theorem thm:gmx-cheeger (Bất đẳng thức Cheeger rời rạc) {lean="none: the discrete Cheeger inequality is not in Mathlib; the proof is long"}
Với mọi đồ thị $G$, $\mu_2 \le 2h(G)$. Nếu $G$ là $k$-chính quy, thì $h(G) \le \sqrt{2k\mu_2}$.
:::

Ta chỉ chứng minh nửa đầu. Cho $X$ đạt giá trị nhỏ nhất, với $s = |X|$, và đặt $\mathbf{x} = \mathbf{1}_X - \frac{s}{n}\mathbf{1}$. Khi đó $\sum_i x_i = 0$, và $x_i - x_j$ bằng $\pm 1$ trên các cạnh từ $X$ tới $\bar X$ và bằng 0 trên các cạnh khác. Vậy @eq:gmx-fiedler-min cho
$$ \mu_2 \le \frac{e(X, \bar X)}{s(n - s)/n} \le \frac{2\,e(X, \bar X)}{s} = 2h(G) , $$
vì $n - s \ge n/2$. Nửa sau khó hơn; ta phát biểu nó không chứng minh, và D22 sẽ quay lại với nó [@alon1986]. Gộp lại, chúng nói rằng một đồ thị không có chỗ thắt cổ chai khi và chỉ khi $\mu_2$ không nhỏ. Các đồ thị có bậc bị chặn và $\mu_2$ bị chặn xa khỏi 0 là các [đồ thị giãn nở]{.idx}.

Chứng minh của nửa sau cũng cho một phương pháp. Sắp xếp các đỉnh theo các phần tử của chúng trong một vectơ Fiedler, và lấy làm $X$ tập tốt nhất trong $n - 1$ tập gồm $j$ đỉnh đầu tiên. Đây là phép phân hoạch phổ. @fig:gmx-fiedler minh họa nó trên một đồ thị có hai cụm.

::: figure fig:gmx-fiedler {fig=d3-gmx-fiedler width=0.85}
Bên trái: một đồ thị có hai cụm, mỗi cụm bảy đỉnh, nối với nhau bằng hai cạnh. Các đỉnh được tô màu theo dấu của phần tử tương ứng trong vectơ Fiedler. Bên phải: các phần tử của vectơ Fiedler, đã sắp xếp. Chỗ đổi dấu, một bước nhảy lớn trong các phần tử đã sắp xếp, cắt hai cạnh giữa hai cụm.
:::

::: check chk:gmx-algebraic-connectivity
1. Tính $\mu_2$ của $K_{1,3}$ từ phổ Laplace của nó, và so sánh với $\kappa$.
2. Với đường đi $P_n$ có $n$ chẵn, tìm một tập $X$ chứng tỏ $h(P_n) \le 2/n$. So sánh điều này với $\mu_2(P_n)$ và nửa đầu của @thm:gmx-cheeger.
3. Vì sao @thm:gmx-fiedler sai với $K_n$?
:::
