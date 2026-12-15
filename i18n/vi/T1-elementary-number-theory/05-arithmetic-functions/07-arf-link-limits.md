---
title: 'Liên hệ: giới hạn của các trung bình'
source: content/T1-elementary-number-theory/05-arithmetic-functions/07-arf-link-limits.md
source_hash: "ccb49267"
translator: agent
reviewed_by: ""
---

Mục này phát biểu lại các ước lượng của @sec:arf-averages dưới dạng giới hạn, dành cho bạn đọc của N1. Các chương sau không phụ thuộc vào nó.

## Cấp trung bình {#sec:arf-limits link=N1}

Các chặn của @sec:arf-averages đúng với mọi $x \geq 1$, và chúng cho ngay các [[limit-of-sequence|giới hạn]]. Chia @thm:arf-divisor-sum cho $x \log x$: thương $D(x)/(x \log x)$ cách 1 không quá $1/\log x$, nên
$$
\lim_{x \to \infty} \frac{1}{x \log x} \sum_{n \leq x} \tau(n) = 1 .
$$
Ta nói $\tau(n)$ có cấp trung bình $\log n$: trung bình của $\tau(n)$ trên $n \leq x$ hành xử như $\log x$, dù $\tau(n) = 2$ với mọi số nguyên tố. Tương tự, @prop:arf-phi-sum cho
$$
\lim_{x \to \infty} \frac{1}{x^2} \sum_{n \leq x} \varphi(n) = \frac{3}{\pi^2}, \qquad \lim_{N \to \infty} \frac{C(N)}{N^2} = \frac{6}{\pi^2} ,
$$
nên $\varphi(n)$ có cấp trung bình $6n/\pi^2$, và mật độ của các cặp nguyên tố cùng nhau là $6/\pi^2$.

Chứng minh của @lem:arf-harmonic chính là tiêu chuẩn tích phân cho [[harmonic-series|chuỗi điều hòa]]. N1 làm nó chặt hơn: hiệu $H(n) - \log n$ giảm dần về [[euler-constant|hằng số Euler]] $\gamma = 0.5772\ldots$, và sai số nhỏ hơn $1/n$. Với điều này, phương pháp hyperbol của @prop:arf-hyperbola cho
$$
\lim_{x \to \infty} \Big( \frac{D(x)}{x} - \log x \Big) = 2\gamma - 1 ,
$$
giới hạn mà @fig:arf-tau-average tiến tới. Theo ký hiệu của D1 và N1, các kết quả này được viết thành $D(x) = x \log x + O(x)$, rồi $D(x) = x \log x + (2\gamma - 1)x + O(\sqrt{x})$, và $\Phi(x) = 3x^2/\pi^2 + O(x \log x)$. Các chặn của chương này cho các hằng số trong $O$ một cách tường minh.
