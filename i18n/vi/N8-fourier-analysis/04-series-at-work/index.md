---
title: "Chuỗi Fourier trong ứng dụng: bất đẳng thức đẳng chu, sự phân bố đều của Weyl và phương trình truyền nhiệt trên đường tròn"
source: content/N8-fourier-analysis/04-series-at-work/index.md
source_hash: "7f0e8ae6"
translator: agent
reviewed_by: ""
---

Lấy một sợi dây khép kín có độ dài $2\pi$ và đặt nó lên mặt bàn thành một đường tròn, một elip hay một hình vuông (@fig:fwrk-opening). Đường tròn bao diện tích lớn nhất. Trong mọi đường cong đóng có cùng độ dài, nó luôn như vậy, và chương này chứng minh điều đó bằng chuỗi Fourier, theo lập luận năm 1902 của Hurwitz.

::: figure fig:fwrk-opening {fig=n8-fwrk-opening width=0.95}
Ba đường cong đóng có độ dài $2\pi$: một đường tròn bán kính $1$, một elip với các bán trục $1.29705$ và $0.64852$, và một hình vuông cạnh $\pi/2$. Diện tích của chúng là $3.14159$, $2.64260$ và $2.46740$, và các tỉ số $4\pi A/L^2$ là $1$, $0.84117$ và $0.78540$.
:::

Cũng những công cụ đó cho biết các phần lẻ của $\sqrt2, 2\sqrt2, 3\sqrt2, \dots$ lấp đầy $[0, 1)$ như thế nào và nhiệt lan truyền trong một vòng ra sao. Mỗi lần như vậy, một bài toán về hàm trở thành một bài toán dễ hơn về các hệ số.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh bất đẳng thức Wirtinger $\lVert f \rVert_2 \le \lVert f' \rVert_2$ cho các hàm có trung bình $0$, và tìm các trường hợp dấu bằng;
- chứng minh bất đẳng thức đẳng chu $4\pi A \le L^2$ cho các đường cong thuộc lớp $C^1$ bằng chuỗi Fourier;
- quyết định bằng tiêu chuẩn Weyl một dãy có phân bố đều modulo $1$ hay không, và áp dụng nó cho $n\alpha$ và cho các chữ số đầu tiên của $2^n$;
- giải phương trình truyền nhiệt trên đường tròn bằng chuỗi Fourier, và chứng minh rằng nghiệm dần tới nhiệt độ ban đầu;
- dùng nhân nhiệt trên đường tròn như một nhân tốt, và chứng minh nguyên lý cực đại;
- đọc ra việc không có đạo hàm từ các khối hệ số bằng nhân de la Vallée Poussin.

## Kiến thức cần có

Từ Chương 1, bạn cần các hệ số $\hat f(n)$, quy tắc $\widehat{f'}(n) = in \hat f(n)$ (@prop:fser-derivative) và tích chập trên đường tròn (@def:fser-convolution, @thm:fser-convolution). Từ Chương 2, bạn cần các nhân tốt (@def:fejr-good-kernel, @thm:fejr-good-kernel), nhân Fejér (@prop:fejr-fejer-formula) và định lý Fejér (@thm:fejr-fejer). Từ N7 hoặc từ Chương 3, bạn cần đẳng thức Parseval (@thm:hilb-parseval, @thm:ltwo-parseval-fejer), và từ N7, bạn cần tính đầy đủ của hệ lượng giác (@thm:hilb-trig-complete). Mục 4.3 dùng định lý Green từ N2 (@prop:area-line-integral). Mục 4.7 dùng hàm Weierstrass của N3 (@def:baire-weierstrass-function).

Như trong Chương 1 và 2, một hàm trên đường tròn $\mathbb{T}$ có chu kỳ $2\pi$, và $\lVert f \rVert_2^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |f|^2 \, d\theta$. Đẳng thức Parseval có dạng $\lVert f \rVert_2^2 = \sum_n |\hat f(n)|^2$ với $f \in L^2(\mathbb{T})$.
