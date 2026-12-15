---
title: Các chặn Chebyshev và định đề Bertrand
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/index.md
source_hash: "d5923bc5"
translator: agent
reviewed_by: ""
---

Có 168 số nguyên tố nhỏ hơn 1000, và 9592 số nhỏ hơn 100000. Euclid đã chứng minh rằng các số nguyên tố không bao giờ hết, nhưng chứng minh của ông không cho biết có bao nhiêu số nguyên tố đến một cận cho trước. @fig:cheb-opening vẽ số đếm $\pi(x)$ đến 1000. Nó tăng chậm hơn $x$ một chút, và nằm giữa $x/\log x$ và $1.26\, x/\log x$.

::: figure fig:cheb-opening {fig=t1-cheb-opening width=0.85}
Số $\pi(x)$ các số nguyên tố không vượt quá $x$, với $x \leq 1000$. Từ $x = 17$ trở đi, hình bậc thang nằm giữa $x/\log x$ (đường cong dưới) và $1.26\, x/\log x$ (đường cong trên).
:::

Chương này chứng minh rằng $\pi(x)$ có cỡ $x/\log x$, sai khác các hằng số nhân. Các công cụ là sơ cấp: số mũ của một số nguyên tố trong $n!$, và hệ số nhị thức trung tâm $\binom{2n}{n}$, gần với $4^n$ và được dựng từ các số nguyên tố đến $2n$. Cũng các công cụ đó chứng minh định đề Bertrand, rằng luôn có một số nguyên tố giữa $n$ và $2n$. Sau đó chương này chứng tỏ rằng tổng các $1/p$ trên các số nguyên tố không bị chặn, và tìm vô hạn số nguyên tố $\equiv 1 \pmod n$. Chương kết thúc bằng các định lý của Dirichlet và của Hadamard và de la Vallée Poussin, mà chứng minh của chúng có trong T3.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\pi(x)$, $\theta(x)$ và $\psi(x)$ với $x$ nhỏ, và giải thích phỏng đoán $x/\log x$ của Gauss và Legendre;
- tính số mũ của một số nguyên tố trong $n!$ bằng công thức Legendre, và trong một hệ số nhị thức bằng định lý Kummer;
- chặn $\binom{2n}{n}$ và tích các số nguyên tố đến $n$, và suy ra các chặn Chebyshev cho $\pi(x)$;
- chứng minh định đề Bertrand bằng phương pháp của Erdős;
- chứng minh rằng $\sum 1/p$ phân kỳ, và rằng có vô hạn số nguyên tố $\equiv 1 \pmod n$;
- phát biểu định lý Dirichlet và định lý số nguyên tố.

## Kiến thức cần có

Từ F1, bạn cần định lý Euclid về các số nguyên tố (@thm:infinitely-many-primes), các [[binomial-coefficient|hệ số nhị thức]] và định lý nhị thức (@thm:binomial-theorem), và [[sieve-of-eratosthenes|sàng Eratosthenes]]. Từ tập này, bạn cần cấp của một phần tử khả nghịch (@def:ord-order, @prop:ord-divides), các số nguyên tố $\equiv 1 \pmod 4$ của @prop:qres-primes-4k1, và từ Chương 5 hàm von Mangoldt $\Lambda$, phép nghịch đảo Möbius và tổng điều hòa (@lem:arf-harmonic). Xuyên suốt, lôgarit là lôgarit tự nhiên.
