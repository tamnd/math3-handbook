---
title: "Tích phân dao động và phương pháp pha dừng"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/index.md
source_hash: "4a9523e7"
translator: agent
reviewed_by: ""
---

Các số $e^{i\lambda x^2}$ có môđun $1$. Với $\lambda$ lớn chúng quay nhanh, và tích phân của chúng trên $[-1, 1]$ nhỏ. Tích phân ấy nhỏ đến mức nào, và phần nào của khoảng cho đóng góp nhiều nhất?

@fig:hos-opening vẽ các tích phân riêng phần thành một đường cong trong mặt phẳng phức. Đường cong gần như thẳng ở gần $x = 0$, và nó cuộn lại ở cả hai đầu.

::: figure fig:hos-opening {fig=n13-hos-opening width=0.8}
Các điểm $\int_0^u e^{it^2} \, dt$ với $-6 \le u \le 6$. Đường cong có tốc độ $1$ và quay ngày càng nhanh. Nó cuộn quanh hai điểm $\pm \frac{\sqrt\pi}{2} \, e^{i\pi/4}$. Khoảng cách giữa hai điểm này là $\sqrt\pi$.
:::

Với $t = \sqrt\lambda \, x$ đường cong này cho tích phân trên $[-1, 1]$: nó xấp xỉ $\sqrt{\pi/\lambda} \, e^{i\pi/4}$. Hầu như toàn bộ giá trị ấy đến từ một khoảng có độ dài cỡ $\lambda^{-1/2}$ quanh điểm mà ở đó đạo hàm của $x^2$ bằng $0$. Chương này làm cho điều đó chính xác trên đường thẳng và trong $\mathbb{R}^n$, rồi dùng nó cho mặt cầu, điểm nguyên và hàm cực đại.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một tích phân mà pha không có điểm tới hạn giảm nhanh hơn mọi lũy thừa của $\frac1\lambda$;
- chặn một tích phân bằng bổ đề van der Corput;
- tính số hạng chính từ các điểm tới hạn;
- tìm sự giảm của biến đổi Fourier của một độ đo mặt;
- đếm các điểm nguyên trong một hình tròn với sai số $O(R^{2/3})$;
- chặn các toán tử dao động trên $L^2$;
- chứng minh định lý cực đại cho các mặt cầu.

## Kiến thức cần có

Bạn cần biến đổi Fourier và công thức tổng Poisson của N8 (@thm:plch-plancherel, @thm:psum-lattice), cùng phép đổi biến trong $\mathbb{R}^n$. Từ cuốn sách này bạn cần @thm:hmx-majorant, @thm:hip-marcinkiewicz và các hàm cắt của @eq:hlp-cutoff.

Chữ $\lambda$ chỉ một tham số dương lớn. Một hàm trơn có đạo hàm mọi cấp, và $C_c^\infty(U)$ là không gian các hàm trơn có giá compact trong tập mở $U$. Biến đổi Fourier là $\hat f(\xi) = \int f(x) \, e^{-2\pi i x \cdot \xi} \, dx$. Với $g$ trên $\mathbb{R}^n$ và $t > 0$ ta viết $g_t(x) = t^{-n} g(\frac xt)$. Mọi tích phân đều hội tụ tuyệt đối, trừ khi trong bài gọi chúng là suy rộng. Hằng số $C$ có thể thay đổi từ dòng này sang dòng khác, nhưng không bao giờ phụ thuộc vào $\lambda$.
