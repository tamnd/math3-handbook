---
title: Các phép thử độc lập
source: content/P1-probability/02-conditional-probability/04-cp-trials.md
source_hash: "1a9b3adc"
translator: agent
reviewed_by: ""
---

Một con bạc thấy vòng quay roulette ra màu đỏ mười lần liên tiếp và đặt cược vào màu đen, vì “đến lượt màu đen rồi”. Mô hình của ta về vòng quay nói rằng các lần quay độc lập. Khi đó mười lần ra đỏ không thay đổi điều gì, và màu đen có cùng xác suất như ở lần quay đầu tiên. Để nói điều này một cách chính xác, ta cần một mô hình có vô hạn lần quay, tất cả đều độc lập. Chương 1 đã gặp một mô hình như vậy cho việc tung đồng xu. Mục này nói rõ tính độc lập có nghĩa gì trong mô hình đó và tính toán với nó.

## Mô hình {#sec:cp-coin-model}

Cố định một số $p$ với $0 < p < 1$, là xác suất ra mặt ngửa. Một kết cục là một dãy vô hạn $\omega = (\omega_1, \omega_2, \dots)$ gồm các số 0 và 1, trong đó $\omega_n = 1$ nghĩa là lần tung thứ $n$ ra mặt ngửa. Vậy $\Omega = \{0, 1\}^{\mathbb{N}_{\ge 1}}$ là tập mọi dãy như vậy. Với một từ hữu hạn $a_1 a_2 \dots a_n$ gồm các chữ 0 và 1, tập
$$[a_1 \dots a_n] = \{\omega \in \Omega : \omega_1 = a_1, \dots, \omega_n = a_n\}$$
gồm các kết cục bắt đầu bằng từ đó. $n$ lần tung đầu cho từ đó, còn các lần tung sau thì tùy ý. Nếu các lần tung độc lập thì xác suất của tập này phải là
$$\mathbb{P}([a_1 \dots a_n]) = p^{k} (1 - p)^{n - k}, \quad \text{trong đó } k = a_1 + \dots + a_n \text{ là số lần ra mặt ngửa.}$$

::: theorem thm:cp-coin-tossing (Mô hình tung đồng xu vô hạn lần)
Gọi $\mathcal{F}$ là $\sigma$-đại số nhỏ nhất trên $\Omega = \{0, 1\}^{\mathbb{N}_{\ge 1}}$ chứa mọi tập $[a_1 \dots a_n]$. Có đúng một độ đo xác suất $\mathbb{P}$ trên $(\Omega, \mathcal{F})$ với $\mathbb{P}([a_1 \dots a_n]) = p^k (1 - p)^{n - k}$ với mọi từ hữu hạn. Trong không gian này, các biến cố $H_n = \{\omega : \omega_n = 1\}$, với $n = 1, 2, \dots$, độc lập toàn phần, và $\mathbb{P}(H_n) = p$.
:::

::: lean thm:cp-coin-tossing
:::

Sự tồn tại và duy nhất của $\mathbb{P}$ là một khẳng định cùng loại với sự tồn tại của xác suất đều trên $[0, 1]$ ở Chương 1, và nó được chứng minh trong N6 theo cùng cách đó. Ta chứng minh phần thứ hai từ phần thứ nhất.

::: proof
Ta thừa nhận sự tồn tại và duy nhất của $\mathbb{P}$ từ N6. Biến cố $H_n$ là hợp rời của $2^{n-1}$ tập $[a_1 \dots a_{n-1} 1]$. Tập có $k$ mặt ngửa trong số $a_1, \dots, a_{n-1}$ có xác suất $p^{k+1} (1-p)^{n-1-k}$, và có $\binom{n-1}{k}$ từ như vậy, nên theo định lý nhị thức
$$\mathbb{P}(H_n) = p \sum_{k=0}^{n-1} \binom{n-1}{k} p^k (1-p)^{n-1-k} = p \, (p + 1 - p)^{n-1} = p.$$
Bây giờ cho $n_1 < n_2 < \dots < n_m$ là hữu hạn lần tung. Biến cố $H_{n_1} \cap \dots \cap H_{n_m}$ cố định $m$ vị trí trong $n_m$ chữ đầu tiên bằng 1 và để $n_m - m$ vị trí còn lại tùy ý. Cộng các xác suất của những từ độ dài $n_m$ thuộc biến cố này theo cùng cách như trên: mỗi vị trí tùy ý góp một thừa số $p + (1 - p) = 1$, và mỗi vị trí cố định góp một thừa số $p$. Vậy $\mathbb{P}(H_{n_1} \cap \dots \cap H_{n_m}) = p^m = \mathbb{P}(H_{n_1}) \cdots \mathbb{P}(H_{n_m})$.
:::

Theo @prop:cp-independent-complements, các biến cố ra mặt sấp $T_n = H_n^c$, và mọi tổ hợp gồm mặt ngửa và mặt sấp tại các lần tung khác nhau, cũng độc lập toàn phần. Vậy trong mô hình này con bạc đã sai: với mọi từ $a_1 \dots a_{10}$,
$$\mathbb{P}(H_{11} \mid [a_1 \dots a_{10}]) = \frac{p^{k+1} (1-p)^{10-k}}{p^k (1-p)^{10-k}} = p.$$
Các lần tung trước không làm thay đổi lần tung tiếp theo.

## Chờ mặt ngửa đầu tiên {#sec:cp-first-head}

Gọi $W_n$ là biến cố “mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$”, tức là $T_1 \cap \dots \cap T_{n-1} \cap H_n$. Theo tính độc lập,
$$\mathbb{P}(W_n) = (1 - p)^{n-1} p.$$
Các biến cố $W_1, W_2, \dots$ rời nhau, và theo chuỗi hình học $\sum_{n \ge 1} (1-p)^{n-1} p = p/(1 - (1 - p)) = 1$. Vậy với xác suất 1, mặt ngửa xuất hiện ở một lần tung nào đó. Ta cũng có thể thấy điều này từ phía bên kia. Biến cố “không bao giờ ra mặt ngửa” là giao của các biến cố co lại $T_1 \cap \dots \cap T_n$, có xác suất $(1 - p)^n$. Theo tính liên tục từ trên của xác suất (Chương 1),
$$\mathbb{P}(\text{không bao giờ ra mặt ngửa}) = \lim_{n \to \infty} (1 - p)^n = 0.$$

::: example ex:cp-taking-turns (Lần lượt tung)
Ann và Ben lần lượt tung một đồng xu có $\mathbb{P}(\text{mặt ngửa}) = p$. Ann tung trước, và người đầu tiên tung được mặt ngửa thắng. Ann thắng khi mặt ngửa đầu tiên xuất hiện ở một lần tung lẻ, nên
$$\mathbb{P}(\text{Ann thắng}) = \sum_{j=0}^{\infty} \mathbb{P}(W_{2j+1}) = \sum_{j=0}^{\infty} (1-p)^{2j} p = \frac{p}{1 - (1 - p)^2} = \frac{1}{2 - p}.$$
Với đồng xu cân đối, Ann thắng với xác suất $2/3$. Được tung trước là một lợi thế lớn. Khi $p$ giảm dần về $0$, trò chơi kéo dài hơn, xác suất thắng của Ann giảm dần về $1/2$, và lợi thế của việc tung trước dần tới 0.
:::

## Các phép thử khác {#sec:cp-other-trials}

Mô hình không đòi hỏi chỉ có hai kết cục. Hãy xét một con xúc xắc được gieo lặp đi lặp lại, các chữ cái được gõ ngẫu nhiên, hay các bệnh nhân trong một thử nghiệm lâm sàng, mỗi người có cùng khả năng khỏi bệnh. Mỗi trường hợp này là một dãy phép thử độc lập, được xây dựng theo cùng cách trên tập các dãy vô hạn kết cục. Từ đây trở đi ta dùng những mô hình như vậy, và thừa nhận sự tồn tại của chúng từ N6.

::: example ex:cp-first-double-six (Đôi sáu đầu tiên)
Gieo hai con xúc xắc lặp đi lặp lại. Ở mỗi lần gieo, một đôi sáu có xác suất $1/36$, độc lập với các lần khác. Xác suất để không có đôi sáu nào trong $n$ lần gieo đầu là $(35/36)^n$. Số này nhỏ hơn $1/2$ lần đầu tiên khi $n = 25$: $(35/36)^{24} \approx 0.509$ và $(35/36)^{25} \approx 0.494$. Vậy với 25 lần gieo, khả năng có một đôi sáu lớn hơn một nửa. Câu hỏi này, do một con bạc thời Pascal đặt ra, đã góp phần khai sinh lý thuyết xác suất.
:::

::: pitfall
“Đến lượt màu đen rồi” là ngụy biện của con bạc. Trong một mô hình các phép thử độc lập, quá khứ không làm thay đổi tương lai. Giả sử một vòng quay thật ra màu đỏ nhiều hơn hẳn một nửa số lần. Khi đó kết luận đúng là mô hình có thể sai, chẳng hạn vòng quay bị lệch. Trong trường hợp đó, màu đỏ dễ ra hơn, chứ không khó ra hơn.
:::

::: check chk:cp-trials
1. Tung một đồng xu cân đối. Tìm xác suất để mặt ngửa đầu tiên xuất hiện ở lần tung thứ 4.
2. Gieo một con xúc xắc cân đối đến khi ra mặt 6 lần đầu. Tìm xác suất để cần nhiều hơn 6 lần gieo.
3. Trong @ex:cp-taking-turns, dùng một con xúc xắc cân đối thay cho đồng xu (người đầu tiên gieo được mặt 6 thắng). Tìm xác suất để người đi trước thắng.
:::
