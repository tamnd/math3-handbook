---
title: "Định lý phổ cho toán tử tự liên hợp compact"
source: content/N7-functional-analysis/10-compact-spectral-theorem/index.md
source_hash: "bb04b813"
translator: agent
reviewed_by: ""
---

Một ma trận đối xứng có một cơ sở trực chuẩn gồm các vectơ riêng, và trong cơ sở này nó là một ma trận đường chéo. Một sợi dây cố định ở hai đầu có các mode $\sin(n \pi x)$, và mỗi hình dạng của sợi dây là một tổng các mode. @fig:cst-opening vẽ bốn mode đầu tiên. Chương này chỉ ra rằng hai sự kiện này là một định lý. Một toán tử tự liên hợp compact trên một không gian Hilbert có dạng đường chéo trong một hệ trực chuẩn gồm các vectơ riêng, và các trị riêng của nó dần tới $0$. Toán tử $K$ của sợi dây là một toán tử như vậy, và các vectơ riêng của nó là các mode.

::: figure fig:cst-opening {fig=n7-cst-opening width=0.8}
Bốn mode đầu tiên $\sin(n \pi x)$ của sợi dây trên $[0, 1]$, với $n = 1, 2, 3, 4$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh định lý phổ cho toán tử tự liên hợp compact;
- đặc trưng các trị riêng bằng nguyên lý min-max, và chặn chúng bằng các hàm thử và thủ tục Rayleigh-Ritz;
- định nghĩa các hàm của một toán tử tự liên hợp compact, căn bậc hai của một toán tử dương và các giá trị kỳ dị của một toán tử compact;
- đồng nhất các toán tử Hilbert-Schmidt trên $L^2$ với các toán tử tích phân có nhân bình phương khả tích;
- khai triển một hạch Mercer bằng định lý Mercer, và tính vết của toán tử của nó;
- giải các phương trình tích phân bằng các hàm riêng, và chứng minh định lý khai triển cho các bài toán Sturm-Liouville của N4.

## Kiến thức cần có

Từ A1 và A2 bạn cần các định lý phổ cho ma trận (@thm:spectral-real, @thm:spec-complex), thương Rayleigh (@thm:rayleigh), căn bậc hai (@thm:spec-square-root) và định lý Courant-Fischer (@thm:man-courant-fischer). Từ N3 bạn cần các toán tử compact (@def:asc-compact-operator) và định lý Dini (@prop:nsp-dini), và từ N6 bạn cần định lý Fubini (@thm:fub-fubini). Từ các chương trước bạn cần các hệ trực chuẩn đầy đủ (@thm:hilb-parseval), các toán tử $V$, $M$ và $K$ của Chương 3 (@sec:bop-examples), miền giá trị số (@thm:sptr-self-adjoint, @prop:sptr-numerical-norm) và các toán tử compact cùng phổ của chúng (@prop:fred-ideal, @thm:fred-spectrum).

Trong chương này, $H$ là một không gian Hilbert trên $\mathbb{K} = \mathbb{R}$ hoặc $\mathbb{C}$, và các định lý đúng cho cả hai trường hợp. Tích trong $\langle x, y \rangle$ tuyến tính theo $y$ và liên hợp tuyến tính theo $x$. Các không gian $L^2[0, 1]$ và $L^2([0, 1]^2)$ mang độ đo Lebesgue. Các chữ $V$, $M$ và $K$ giữ nghĩa của Chương 3. Các trị riêng khác không của một toán tử tự liên hợp compact là $\mu_1, \mu_2, \ldots$, và $e_1, e_2, \ldots$ là các vectơ riêng trực chuẩn ứng với chúng.
