---
title: "Các nguyên lý bất định"
source: content/N8-fourier-analysis/11-uncertainty/index.md
source_hash: "259b88ca"
translator: agent
reviewed_by: ""
---

Hàm Gauss $e^{-\pi a x^2}$ có biến đổi $a^{-1/2} e^{-\pi \xi^2 / a}$. Với $a = 4$ hàm hẹp và biến đổi của nó rộng. Với $a = \frac14$ hàm rộng và biến đổi của nó hẹp (@fig:uncp-opening). Độ rộng của hàm tại nửa chiều cao là $2 \sqrt{\ln 2 / (\pi a)}$, và độ rộng của biến đổi là $2 \sqrt{a \ln 2 / \pi}$. Tích của chúng là $\frac{4 \ln 2}{\pi} = 0.8825$ với mọi $a$.

::: figure fig:uncp-opening {fig=n8-uncp-opening width=0.95}
Bên trái: các hàm Gauss $e^{-\pi a x^2}$ với $a = \frac14, 1, 4$. Bên phải: các biến đổi của chúng, với các chiều cao $2, 1, \frac12$. Các chấm đánh dấu nửa của mỗi chiều cao.
:::

Chương này cho thấy rằng không hàm nào thoát khỏi sự đánh đổi này. Các kết quả là các nguyên lý bất định, và mỗi nguyên lý có cách đo độ rộng riêng. Bất đẳng thức Heisenberg dùng phương sai. Định lý Hardy dùng các cận Gauss, và định lý Paley-Wiener dùng giá. Trên một nhóm cyclic hữu hạn ta đếm các điểm mà tại đó một hàm khác $0$. Mục cuối mô tả một hàm đồng thời theo thời gian và theo tần số, với một cửa sổ trượt.

## Mục tiêu

Sau chương này, bạn có thể:

- tính độ phân tán của một hàm và của biến đổi của nó, và so sánh tích của chúng với $\frac{1}{4\pi}$;
- chứng minh bất đẳng thức Heisenberg trên $L^2(\mathbb{R})$, và tìm mọi hàm cho dấu bằng;
- giải thích bất đẳng thức này như trị riêng nhỏ nhất của dao động tử điều hòa;
- chứng minh định lý Hardy bằng một nguyên lý cực đại cho các hình quạt;
- nhận ra một hàm có băng tần giới hạn từ độ tăng của mở rộng của nó lên $\mathbb{C}$;
- cho cận của giá của một hàm trên $\mathbb{Z}/N\mathbb{Z}$ và của biến đổi của nó;
- tính một biến đổi Fourier thời gian ngắn và đọc một phổ đồ.

## Kiến thức cần có

Từ Chương 5 bạn cần biến đổi của hàm Gauss (@thm:ftr-gaussian), các quy tắc cho phép tịnh tiến và phép co giãn (@prop:ftr-rules), và phép nghịch đảo (@thm:ftr-inversion). Từ Chương 6 bạn cần định lý Plancherel (@thm:plch-plancherel) và các hàm Hermite (@def:plch-hermite). Mục 11.5 tiếp tục việc nghiên cứu các hàm có băng tần giới hạn của Mục 7.6 (@def:psum-band-limited). Từ N5 bạn cần các hàm nguyên (@def:hol-entire), định lý đồng nhất (@thm:cif-identity), định lý Liouville (@thm:cif-liouville) và nguyên lý môđun cực đại (@cor:cif-maximum-boundary). Từ N6 bạn cần sự hội tụ bị trội (@thm:mct-dominated), định lý Fubini (@thm:fub-fubini) và các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous). Mục 11.6 dùng phép biến đổi trên $\mathbb{Z}/N\mathbb{Z}$ (@def:fagr-fourier), và nhắc lại nó.

Như trước, $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} \, dx$ và $\langle f, g \rangle = \int \overline{f} g$. Với $f \in L^2(\mathbb{R})$ ta cũng viết $\hat f$ cho biến đổi Fourier-Plancherel $\mathcal{F} f$ của nó (@def:plch-transform-l2). Chuẩn của $L^2(\mathbb{R})$ là $\lVert \cdot \rVert$, không có chỉ số dưới. Với một hàm $g$ không nằm trong $L^2(\mathbb{R})$ ta đặt $\lVert g \rVert = \infty$. Ta viết $xf$ và $\xi \hat f$ cho các hàm $x \mapsto x f(x)$ và $\xi \mapsto \xi \hat f(\xi)$.
