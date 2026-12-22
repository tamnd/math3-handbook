---
title: "Những áp dụng đầu tiên vào phương trình vi phân"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/index.md
source_hash: "adbf21f6"
translator: agent
reviewed_by: ""
---

Để giải $u - u'' = f$ trên đường thẳng, ta đã không lấy tích phân hai lần. Chương 5 lấy biến đổi, chia cho $1 + 4\pi^2 \xi^2$, rồi quay lại. @fig:fpde-opening cho thấy con đường này. Chương này đi con đường ấy cho bốn phương trình của vật lý: nhiệt, sóng, nhiệt độ dừng trong một nửa mặt phẳng, và chuyển động của một hạt lượng tử tự do.

::: figure fig:fpde-opening {fig=n8-fpde-opening width=0.9}
Hai cách áp dụng $\Delta$. Cách trực tiếp lấy đạo hàm. Cách kia lấy biến đổi, nhân với $-4\pi^2 |\xi|^2$, và lấy biến đổi ngược.
:::

Sau phép biến đổi mỗi phương trình là một phương trình vi phân thường theo thời gian $t$, với một phương trình cho mỗi tần số $\xi$. Thừa số cho nhiệt, $e^{-4\pi^2 t |\xi|^2}$, làm các tần số cao trở nên nhỏ. Các thừa số cho sóng giữ nguyên năng lượng, và thừa số cho phương trình Schrödinger có giá trị tuyệt đối $1$.

## Mục tiêu

Sau chương này, bạn có thể:

- giải phương trình truyền nhiệt trên $\mathbb{R}^n$ với dữ kiện trong $\mathcal{S}$, $L^p$, $L^\infty$ và $\mathcal{S}'$, và nói nghiệm dần đến dữ kiện theo nghĩa nào;
- chứng minh tính duy nhất cho các nghiệm có độ tăng đa thức;
- giải phương trình sóng, dẫn ra công thức d’Alembert, và chứng minh rằng năng lượng không đổi;
- tìm hàm điều hòa bị chặn trong một nửa mặt phẳng với các giá trị biên cho trước, và hàm liên hợp của nó;
- định nghĩa các nhân tử Fourier trên $\mathcal{S}'$ và trên $L^2$, và chứng tỏ rằng $u - \Delta u = f$ được thêm hai đạo hàm trong thang $H^s$;
- giải phương trình Schrödinger tự do, và chứng minh rằng các nghiệm của nó giảm trong khi chuẩn $L^2$ của chúng không đổi.

## Kiến thức cần có

Từ Chương 5 bạn cần phép nghịch đảo (@thm:ftr-inversion), định lý tích chập (@thm:ftr-convolution) và nhân Gauss (@eq:ftr-gauss-kernel). Từ Chương 6 bạn cần định lý Plancherel (@thm:plch-plancherel) và biến đổi Hilbert (@def:plch-hilbert). Từ Chương 8 bạn cần các phân bố ôn hòa (@def:tdis-tempered), các hàm tăng ôn hòa (@def:tdis-temperate-growth), các quy tắc cho phép biến đổi (@prop:tdis-rules, @thm:tdis-isomorphism) và các không gian Sobolev (@def:tdis-sobolev) với phép nhúng của chúng (@thm:tdis-sobolev-embedding). Mục 4.5 giải phương trình truyền nhiệt trên đường tròn.

Từ N2 bạn cần [[heat-equation|phương trình truyền nhiệt]] và [[laplacian|toán tử Laplace]]. Từ N5 bạn cần các hàm điều hòa với nguyên lý phản xạ (@thm:harm-schwarz-reflection), định lý Liouville (@cor:harm-liouville) và định lý đồng nhất (@thm:cif-identity). Từ N6 bạn cần sự hội tụ bị trội (@thm:mct-dominated), phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative), bất đẳng thức Young (@prop:lsp-young-convolution) và tính liên tục của phép tịnh tiến trong $L^p$ (@prop:lsp-translation).
