---
title: Tóm tắt
source: content/T1-elementary-number-theory/05-arithmetic-functions/summary.md
source_hash: "ee3cb6ce"
translator: agent
reviewed_by: ""
---

- Một hàm nhân tính được xác định bởi các giá trị của nó tại các lũy thừa nguyên tố. Nếu $f$ nhân tính, thì $\sum_{d \mid n} f(d)$ cũng vậy (@thm:arf-multiplicative-sum), và điều này cho các công thức của $\tau$ và $\sigma$ (@prop:arf-tau-sigma-formulas).
- Các số hoàn hảo chẵn chính là các số $2^{p-1}(2^p - 1)$ với $2^p - 1$ là số nguyên tố Mersenne (@thm:arf-euclid-euler), và $2^p - 1$ chỉ có thể nguyên tố khi $p$ nguyên tố (@prop:arf-mersenne-prime-exponent). Chưa ai biết một số hoàn hảo lẻ nào.
- Với tích chập Dirichlet $f * g$, một hàm có nghịch đảo khi và chỉ khi $f(1) \neq 0$ (@thm:arf-convolution-group), và các hàm nhân tính tạo thành một nhóm con (@prop:arf-convolution-multiplicative).
- Nghịch đảo của $\mathbf{1}$ là $\mu$. Vậy $g = f * \mathbf{1}$ khi và chỉ khi $f = g * \mu$ (@thm:arf-mobius-inversion). Các ví dụ là $\varphi = \mu * \mathrm{id}$ (@prop:arf-phi-mobius) và phép đếm các vòng cổ nguyên thủy và các đa thức bất khả quy (@prop:arf-irreducible-count).
- $\sum_{n \leq x} \tau(n)$ bằng $x \log x$ với sai số không quá $x$ (@thm:arf-divisor-sum), và phương pháp hyperbol cải thiện sai số thành $O(\sqrt{x})$ (@prop:arf-hyperbola). $\sum_{n \leq x} \varphi(n)$ bằng $3x^2/\pi^2$ với sai số không quá $x(2 + \log x)$ (@prop:arf-phi-sum), nên hai số nguyên nguyên tố cùng nhau với xác suất gần $6/\pi^2$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau(n)$ | số các ước dương của $n$ | @sec:arf-functions |
| $\sigma(n)$ | tổng các ước dương của $n$ | @sec:arf-functions |
| $\sigma_k(n)$ | tổng các lũy thừa bậc $k$ của các ước dương của $n$ | @sec:arf-functions |
| $\omega(n)$ | số các ước nguyên tố phân biệt của $n$ | @sec:arf-functions |
| $\Omega(n)$ | số các thừa số nguyên tố của $n$, tính cả bội | @sec:arf-functions |
| $\mu(n)$ | hàm Möbius, bằng 0 khi một số chính phương lớn hơn 1 chia hết $n$ và bằng $(-1)^k$ khi $n$ là tích của $k$ số nguyên tố phân biệt | @sec:arf-functions |
| $\lambda(n)$ | hàm Liouville $(-1)^{\Omega(n)}$ | @sec:arf-functions |
| $\Lambda(n)$ | hàm von Mangoldt, bằng $\log p$ khi $n$ là một lũy thừa của số nguyên tố $p$ và bằng 0 trong trường hợp còn lại | @sec:arf-functions |
| $f * g$ | tích chập Dirichlet của hai hàm số học, tổng của $f(d) g(n/d)$ trên các ước $d$ của $n$ | @sec:arf-convolution |
