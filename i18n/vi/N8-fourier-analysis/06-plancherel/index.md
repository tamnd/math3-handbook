---
title: "Định lý Plancherel"
source: content/N8-fourier-analysis/06-plancherel/index.md
source_hash: "44bd4be7"
translator: agent
reviewed_by: ""
---

Hàm hộp $\chi = \mathbf{1}_{[-1/2, 1/2]}$ có biến đổi $\hat \chi(\xi) = \frac{\sin \pi \xi}{\pi \xi}$. Chương 5 tìm ra rằng bình phương của biến đổi này có tích phân $1$ trên đường thẳng (@eq:ftr-sinc-square). Bình phương của hàm hộp cũng có tích phân $1$ (@fig:plch-opening). Chương này chứng minh rằng một hàm và biến đổi của nó luôn có cùng tích phân của bình phương, và dùng điều này để cho mọi hàm bình phương khả tích một biến đổi.

::: figure fig:plch-opening {fig=n8-plch-opening width=0.95}
Bên trái: $\chi^2$, bình phương của hàm hộp, có diện tích $1$. Bên phải: $\big(\frac{\sin \pi \xi}{\pi \xi}\big)^2$ trên $[-4, 4]$. Diện tích tô nền trên $[-4, 4]$ là $0.9747$, và trên cả đường thẳng nó là $1$.
:::

Hàm $\frac{\sin \pi x}{\pi x}$ bình phương khả tích, nhưng nó không khả tích, nên tích phân của @def:ftr-fourier-transform không định nghĩa biến đổi của nó. Biến đổi của nó phải là hàm hộp. Định lý Plancherel làm cho điều này chính xác: phép biến đổi mở rộng thành một ánh xạ từ $L^2(\mathbb{R}^n)$ lên chính nó, giữ nguyên độ dài và góc.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ cho các hàm Schwartz bằng công thức nhân;
- mở rộng phép biến đổi thành một toán tử unita của $L^2(\mathbb{R}^n)$, và tính nó như một giới hạn của các tích phân trên các hình cầu;
- tính các tích phân như $\int (\sin x / x)^4 \, dx$ từ chuẩn của một hàm hoặc của hàm tự tương quan của nó;
- tìm các trị riêng của phép biến đổi bằng các hàm Hermite, và chứng minh rằng các hàm này tạo thành một hệ trực chuẩn đầy đủ;
- định nghĩa biến đổi Hilbert bằng hàm nhân của nó, và viết nó như một giá trị chính;
- phát biểu bất đẳng thức Hausdorff-Young, và nói vì sao các số mũ $p > 2$ cần Chương 8.

## Kiến thức cần có

Từ Chương 5 bạn cần phép biến đổi trên $L^1$ (@def:ftr-fourier-transform) với các quy tắc của nó (@prop:ftr-rules), hàm Gauss (@thm:ftr-gaussian), không gian Schwartz $\mathcal{S}(\mathbb{R}^n)$ (@def:ftr-schwartz) và tính trù mật của nó (@prop:ftr-schwartz-dense), công thức nhân (@thm:ftr-multiplication) và phép nghịch đảo Fourier (@thm:ftr-inversion). Từ N6 bạn cần bất đẳng thức Hölder (@thm:lsp-holder) và tính đầy đủ của $L^p$ (@thm:lsp-riesz-fischer). Bạn cũng cần sự hội tụ bị trội (@thm:mct-dominated), định lý Fubini (@thm:fub-fubini) và định lý Riesz về dãy con (@prop:lsp-riesz-subsequence). Từ N7 bạn cần các hệ trực chuẩn đầy đủ (@def:hilb-complete-system) và đẳng thức Parseval (@thm:hilb-parseval). Mục 6.3 dùng phép mở rộng các ánh xạ liên tục đều từ N3 (@thm:cmpl-extension), và Mục 6.6 dùng tích phân Dirichlet (@prop:res-dirichlet-integral) và các giá trị chính (@def:res-principal-value) từ N5.

Như trong @def:ftr-fourier-transform, $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$ với $f \in L^1(\mathbb{R}^n)$. Trên $L^2(\mathbb{R}^n)$ tích trong là $\langle f, g \rangle = \int \overline{f} g$, tuyến tính liên hợp theo $f$ như trong N7, và $\lVert f \rVert_2^2 = \langle f, f \rangle$.
