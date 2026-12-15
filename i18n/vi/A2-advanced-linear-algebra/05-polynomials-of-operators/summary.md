---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/summary.md
source_hash: "88fdad00"
translator: agent
reviewed_by: ""
---

- Các đa thức trên một trường chia được với số dư, và số dư có bậc nhỏ hơn bậc của số chia (@prop:minp-division). Thuật toán Euclid tính ước chung lớn nhất chuẩn hóa $g$ và các đa thức $s, t$ với $s a + t b = g$ (@prop:minp-bezout). Mỗi đa thức bậc dương là tích của các đa thức bất khả quy theo đúng một cách, không kể thứ tự và các nhân tử hằng (@prop:minp-unique-factorization).
- Với một toán tử $T$ và một đa thức $p$, toán tử $p(T)$ thay $x$ bằng $T$. Ánh xạ $p \mapsto p(T)$ giữ tổng và tích, nên các đa thức của $T$ giao hoán với nhau, và hạt nhân cùng ảnh của chúng bất biến dưới $T$. Nếu $Tv = \lambda v$, thì $p(T) v = p(\lambda) v$, và các trị riêng của $p(T)$ là các số $p(\lambda)$ (@prop:minp-spectral-mapping).
- Các đa thức triệt tiêu $T$ là các bội của một đa thức chuẩn hóa $m_T$, đa thức tối tiểu (@thm:minp-minimal-polynomial). Các nghiệm của nó là các trị riêng của $T$. Đa thức tối tiểu $m_{T,v}$ của một vectơ đến từ quan hệ tuyến tính đầu tiên trong dãy Krylov $v, Tv, T^2 v, \dots$, và $m_T$ là bội chung nhỏ nhất của các $m_{T,v_i}$ trên một cơ sở (@prop:minp-lcm).
- Định lý Cayley-Hamilton: $\chi_T(T) = 0$ (@thm:minp-cayley-hamilton). Vậy $m_T$ chia hết $\chi_T$, và hai đa thức có cùng các nhân tử bất khả quy. Chứng minh bằng ma trận phụ hợp đúng trên mọi vành giao hoán. Phép thay $\det(TI - T) = 0$ không phải là một chứng minh.
- Nếu $m_T = p_1^{e_1} \cdots p_k^{e_k}$ với các $p_i$ bất khả quy, chuẩn hóa và phân biệt, thì $V$ là tổng trực tiếp của các không gian con bất biến $V_i = \ker p_i(T)^{e_i}$, và các phép chiếu lên chúng là những đa thức của $T$ do đẳng thức Bézout cho (@thm:minp-primary-decomposition).
- Một toán tử chéo hóa được đúng khi đa thức tối tiểu của nó tách thành các nhân tử bậc nhất phân biệt (@thm:minp-diagonalizable). Một $m_T$ không có nhân tử bình phương thì có $\gcd(m_T, m_T') = 1$, điều mà thuật toán Euclid kiểm tra được mà không cần tìm nghiệm. Thu hẹp của một toán tử chéo hóa được lên các không gian con bất biến thì chéo hóa được.
- Nếu $m_T$ tách thành các nhân tử bậc nhất, thì $T = S + N$ theo đúng một cách với $S$ chéo hóa được, $N$ lũy linh và $SN = NS$, và $S$ và $N$ là các đa thức của $T$ (@thm:minp-jordan-chevalley). Khi đó $e^{tT} = e^{tS} e^{tN}$, và chuỗi của $e^{tN}$ dừng lại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F[x]$ | các đa thức theo $x$ với hệ số trong một trường $F$ | @sec:minp-polynomials |
| $\gcd(a, b)$ | ước chung lớn nhất chuẩn hóa của hai đa thức | @sec:minp-polynomials |
| $m_T$ | đa thức tối tiểu của một toán tử $T$ | @sec:minp-minimal-polynomial |
| $m_{T,v}$ | đa thức tối tiểu của vectơ $v$ dưới $T$ | @sec:minp-minimal-polynomial |
