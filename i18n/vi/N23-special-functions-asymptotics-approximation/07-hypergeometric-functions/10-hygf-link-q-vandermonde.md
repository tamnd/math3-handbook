---
title: "Liên kết: một dạng q của tổng Vandermonde"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/10-hygf-link-q-vandermonde.md
source_hash: "de817e2c"
translator: agent
reviewed_by: ""
---

## Một dạng q của tổng Vandermonde {#sec:hygf-link-subspaces link=D2}

Tổng Vandermonde với các số nguyên $m, n, k \ge 0$ là đồng nhất thức quen thuộc
$$ \binom{m + n}{k} = \sum_{j=0}^{k} \binom mj \binom{n}{k - j} . $$ {#eq:hygf-binomial-vandermonde}
Sau đây là con đường đi từ @cor:hygf-vandermonde. Tỉ số của hai số hạng liên tiếp là $\frac{(j - m)(j - k)}{(j + 1)(j + n - k + 1)}$. Vậy với $n \ge k$, tổng là $\binom nk F(-m, -k; n - k + 1; 1)$. Theo @eq:hygf-vandermonde, tổng bằng $\binom nk \frac{(n + m - k + 1)_k}{(n - k + 1)_k}$, và số này là $\binom{m + n}{k}$. Một chứng minh bằng phép đếm thì ngắn hơn. Ta chia một tập có $m + n$ phần tử thành hai phần có $m$ và $n$ phần tử. Một tập con có $k$ phần tử có $j$ phần tử trong phần thứ nhất và $k - j$ phần tử trong phần thứ hai.

D2 thay các tập con của một tập bằng các không gian con của một không gian vectơ trên một trường có $q$ phần tử. Số không gian con có số chiều $k$ trong một không gian có số chiều $n$ là hệ số nhị thức Gauss $\binom nk_q$. Phép đếm các cặp có thêm một thừa số, vì một không gian con không phải là tổng của các phần của nó trong hai hạng tử trực tiếp. Kết quả là @thm:qan-q-vandermonde:
$$ \binom{m + n}{k}_q = \sum_{j=0}^{k} q^{j (n - k + j)} \binom mj_q \binom{n}{k - j}_q . $$
Với $m = n = 1$ và $k = 1$, công thức nói rằng một mặt phẳng có $1 + q$ đường thẳng đi qua 0. Khi $q \to 1$, công thức trở thành @eq:hygf-binomial-vandermonde.

Có cả một lý thuyết hoàn chỉnh thuộc loại này. Thay cho ký hiệu Pochhammer, lý thuyết này dùng tích $(1 - x)(1 - xq) \cdots (1 - xq^{n-1})$. Khi đó tỉ số của hai số hạng liên tiếp của một chuỗi là một hàm hữu tỉ của $q^n$, chứ không phải của $n$. Các tổng của chương này, tích phân Euler và định lý Pfaff-Saalschütz đều có một dạng $q$. Không phần nào về sau phụ thuộc vào mục này.

::: check chk:hygf-link-q-vandermonde
1. Kiểm tra đồng nhất thức dạng $q$ với $m = 2$, $n = 1$, $k = 1$.
2. Một không gian có số chiều 3 trên trường có 2 phần tử có bao nhiêu đường thẳng đi qua 0?
:::
