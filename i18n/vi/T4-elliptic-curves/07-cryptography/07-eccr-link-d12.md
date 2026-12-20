---
title: "Liên kết: thời gian chạy trong thuật toán"
source: content/T4-elliptic-curves/07-cryptography/07-eccr-link-d12.md
source_hash: "176a1e7f"
translator: agent
reviewed_by: ""
---

D12 đo các thuật toán bằng thời gian chạy của chúng trên một máy mô hình. Mục này đặt các phương pháp của chương này lên thang đo đó; các chương sau không dùng mục này.

## Thời gian đa thức, dưới mũ và mũ {#sec:eccr-link-running-time link=D12}

D12 đếm các bước của một chương trình trên [[word-ram|máy RAM theo từ]] (@def:amz-word-ram), mà mỗi từ chứa một số nguyên $w$ bit. [[worst-case-cost|Chi phí trong trường hợp xấu nhất]] $T(n)$ là số bước lớn nhất trên các đầu vào có cỡ $n$ (@def:amz-worst-case). Một phương pháp chạy trong [[polynomial-time|thời gian đa thức]] nếu $T(n) = O(n^k)$ với một hằng số $k$ (@def:npc-class-p).

Với số học, cỡ của đầu vào là số bit, chứ không phải bản thân con số. Một số nguyên $n$ có cỡ $\ell = \log_2 n$. Phép chia thử tới $\sqrt{n}$ tốn khoảng $2^{\ell/2}$ bước, tức là mũ theo $\ell$. Phép cộng modulo $n$ tốn $O(\ell)$ bước trên các từ khi $w$ cố định. Phép nhân theo cách học ở trường tốn $O(\ell^2)$, và phương pháp của Karatsuba tốn $\Theta(\ell^{\log_2 3})$ (@thm:dac-karatsuba, [[karatsuba-algorithm|thuật toán Karatsuba]]). Một phép nghịch đảo bằng thuật toán Euclid tốn $O(\ell^2)$. Vậy một phép toán nhóm trên một đường cong trên $\mathbb{F}_p$ tốn $O(\ell^2)$, và phương pháp nhân đôi và cộng tính $nP$ trong $O(\ell^3)$ bước: thời gian đa thức.

Hàm $L_x[\alpha, c]$ của @eq:eccr-subexp nội suy giữa hai đầu mút. Với $\alpha = 0$, nó là $(\ln x)^c$, một đa thức theo $\ell$. Với $\alpha = 1$, nó là $x^c = 2^{c\ell}$, mũ theo $\ell$. Một phương pháp với $0 < \alpha < 1$ được gọi là dưới mũ. Bảng sau đặt các phương pháp của chương này lên thang đo đó, như các hàm của cấp nhóm $n$ hoặc của ước $p$ mà chúng tìm ra.

| Phương pháp | Bài toán | Thời gian chạy |
|---|---|---|
| Nhân đôi và cộng | $nP$ với $n$ dài $\ell$ bit | $O(\ell)$ phép toán nhóm |
| Bước nhỏ bước lớn, rho | logarit rời rạc trong một nhóm cấp $n$ | $\sqrt{n} = L_n[1, 1/2]$ |
| Pohlig-Hellman | như trên, $q$ là ước nguyên tố lớn nhất của $n$ | khoảng $\sqrt{q}$ |
| Phương pháp đường cong eliptic | một ước nguyên tố $p$ của $n$ | $L_p[1/2, \sqrt{2}]$ |
| Sàng trường số | các ước của $n$ | $L_n[1/3, (64/9)^{1/3}]$ |

Thời gian ở hai dòng cuối đúng với $c + o(1)$ thay cho $c$, và $(64/9)^{1/3} \approx 1.923$. Thời gian của ECM dựa trên một giả thuyết chưa được chứng minh về các số trơn trong các khoảng ngắn (@sec:eccr-ecm). Thời gian của sàng trường số là heuristic. Con số $\sqrt{n}$ của rho giả thiết rằng bước đi của nó hành xử như một ánh xạ ngẫu nhiên. Chỉ các chặn cho phương pháp nhân đôi và cộng, cho các bước nhỏ và bước lớn, và cho Pohlig-Hellman với các bước nhỏ là đã được chứng minh.

Thang đo này giải thích các cỡ khóa của @fig:eccr-key-sizes. Với một môđun $n$ dài 3072 bit, bỏ đi $o(1)$, sàng trường số cần khoảng $2^{139}$ bước. Rho trên một đường cong 256 bit cần khoảng $2^{128}$. ECM trên cùng môđun đó, với $p$ dài 1536 bit, sẽ cần khoảng $2^{176}$, nên nó thua sàng khi tấn công RSA. Nó thắng khi $n$ có một ước nhỏ: với $p$ dài 128 bit, nó cần khoảng $2^{41}$ bước, bất kể cỡ của $n$.

Hai chi phí này cắt nhau. Với một môđun 1024 bit, sàng cần khoảng $2^{87}$ bước, và ECM cần chừng ấy bước khi $p$ dài khoảng 454 bit. ECM nhanh hơn với $p$ nhỏ hơn, còn sàng nhanh hơn với $p$ lớn hơn. Với 3072 bit, điểm cắt nằm gần 1018 bit. Các con số này bỏ đi $o(1)$ và chi phí của một bước, nên chúng cho thấy hình dáng của phép so sánh, chứ không phải các giới hạn chính xác.

Chi phí của một đường cong trong ECM cũng là một phép đếm kiểu D12. Các bước $Q \leftarrow kQ$ với $k \leq B$ mỗi bước tốn $O(\log k)$ phép toán nhóm, nên tổng cộng là $O(\log_2 B!)$. Theo @prop:amz-log-factorial, con số này là $O(B \log B)$ phép toán nhóm.

::: check chk:eccr-link-d12
1. Chứng minh rằng $L_x[1/2, c]$ tăng nhanh hơn mọi lũy thừa của $\ln x$ và chậm hơn $x^\epsilon$ với mọi $\epsilon > 0$.
2. Một phương pháp phân tích thừa số cần $\sqrt[4]{n}$ bước. Nó là đa thức, dưới mũ hay mũ theo cỡ của $n$?
:::
