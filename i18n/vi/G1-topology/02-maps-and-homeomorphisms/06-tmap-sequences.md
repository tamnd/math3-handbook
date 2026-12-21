---
title: Dãy và tính liên tục
source: content/G1-topology/02-maps-and-homeomorphisms/06-tmap-sequences.md
source_hash: "6843fa7a"
translator: agent
reviewed_by: ""
---

Trong một không gian mêtric, một ánh xạ liên tục đúng khi nó giữ nguyên giới hạn của các dãy (@prop:mcont-sequential). Trong một không gian tôpô, chỉ một nửa của điều này còn đúng.

::: proposition prop:tmap-sequential (Ánh xạ liên tục giữ nguyên giới hạn)
Cho $f \colon X \to Y$ liên tục tại $x$, và cho $x_n \to x$ trong $X$ (@def:tsp-convergence). Khi đó $f(x_n) \to f(x)$.
:::

::: proof
Cho $V$ là một lân cận của $f(x)$. Có một lân cận $U$ của $x$ với $f(U) \subseteq V$. Có một $N$ sao cho $x_n \in U$ với $n \ge N$, và khi đó $f(x_n) \in V$ với $n \ge N$.
:::

::: lean prop:tmap-sequential
:::

Chiều ngược lại không đúng. Chứng minh của nó trong N3 dùng các hình cầu bán kính $1/n$ quanh một điểm, một họ đếm được các lân cận co lại về điểm đó. Có những không gian không có họ như vậy.

::: example ex:tmap-cocountable (Một ánh xạ giữ nguyên giới hạn mà không liên tục)
Cho $\mathbb{R}_c$ là $\mathbb{R}$ với tôpô đối đếm được, và cho $\mathbb{R}_d$ là $\mathbb{R}$ với tôpô rời rạc. Theo @prop:tsp-cocountable-sequences, một dãy hội tụ tới $x$ trong $\mathbb{R}_c$ đúng khi $x_n = x$ với mọi $n$ kể từ một chỉ số nào đó. Trong $\mathbb{R}_d$ điều đó cũng đúng, vì $\{ x \}$ là một lân cận của $x$. Vậy ánh xạ đồng nhất $\mathbb{R}_c \to \mathbb{R}_d$ giữ nguyên mọi giới hạn. Nó không liên tục: $\{ 0 \}$ mở trong $\mathbb{R}_d$, nhưng không mở trong $\mathbb{R}_c$, vì phần bù của nó không đếm được.
:::

@fig:tmap-sequential cho thấy vì sao dãy $x_n = 1/n$ không hội tụ tới $0$ trong $\mathbb{R}_c$: tập mọi điểm khác các $x_n$ là tập mở, nó chứa $0$, và nó không chứa $x_n$ nào.

::: figure fig:tmap-sequential {fig=g1-tmap-sequential width=0.95}
Trên: đường thẳng đối đếm được. Tập đậm $U = \mathbb{R} \setminus \{ x_1, x_2, \dots \}$ mở và chứa $0$, nên $x_n = 1/n$ không hội tụ tới $0$. Dưới: đường thẳng rời rạc, trong đó $\{ 0 \}$ là tập mở. Ánh xạ đồng nhất giữ nguyên giới hạn, nhưng nghịch ảnh của $\{ 0 \}$ không mở.
:::

Từ đây có hai lối ra. Chương 6 chỉ ra rằng chiều ngược lại đúng khi mỗi điểm có một họ đếm được các lân cận dùng để kiểm tra sự hội tụ, như trong một không gian mêtric. Chương 8 thay các dãy bằng các lưới, được đánh chỉ số bởi một tập định hướng bất kỳ, và với các lưới thì chiều ngược lại đúng trong mọi không gian.

::: check chk:tmap-sequences
1. Cho $X$ có tôpô rời rạc. Những dãy nào của $X$ hội tụ? Chứng minh rằng mỗi ánh xạ từ $X$ vào một không gian giữ nguyên giới hạn của các dãy.
2. Chứng minh rằng một ánh xạ từ $\mathbb{R}_c$ vào một không gian bất kỳ giữ nguyên giới hạn của các dãy.
:::
