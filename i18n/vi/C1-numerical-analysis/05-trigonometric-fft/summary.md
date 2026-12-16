---
title: "Tóm tắt"
source: content/C1-numerical-analysis/05-trigonometric-fft/summary.md
source_hash: "bc124ab5"
translator: agent
reviewed_by: ""
---

- Đa thức nội suy lượng giác của $N$ mẫu cách đều có các hệ số $\tilde{c}_k = F_k/N$, trong đó $F$ là biến đổi Fourier rời rạc không chuẩn hóa của các mẫu (@def:tgi-interpolant). Với $N$ chẵn, số hạng cao nhất là $\tilde{c}_{N/2} \cos(Nx/2)$. Đa thức nội suy tồn tại, duy nhất trong không gian $N$ chiều của nó, và thực với dữ liệu thực (@thm:tgi-interpolant).
- Sóng $e^{i(k + N)x}$ có cùng các mẫu như $e^{ikx}$. Vậy $\tilde{c}_k$ là tổng của các hệ số chính xác $c_{k + mN}$ (@thm:tgi-aliasing), và sai số nội suy không quá hai lần phần đuôi $\sum_{\lvert k \rvert \ge N/2} \lvert c_k \rvert$.
- Với một hàm tuần hoàn giải tích trong dải $\lvert \operatorname{Im} z \rvert < a$, các hệ số giảm như $e^{-a \lvert k \rvert}$ và sai số nội suy giảm như $e^{-aN/2}$ (@thm:tgi-geometric). Công thức hình thang cho một hàm như vậy có sai số cỡ $e^{-aN}$ (@prop:tgi-trapezoid-periodic).
- FFT cơ số 2 tách một biến đổi độ dài $N$ thành hai biến đổi độ dài $N/2$ và ghép chúng bằng $N/2$ phép toán cánh bướm (@def:tgi-butterfly). Nó tốn $\frac{N}{2} \log_2 N$ phép nhân phức (@thm:tgi-fft-count). Dạng lặp áp dụng hoán vị đảo bit trước tiên (@def:tgi-bit-reversal), và biến đổi ngược là một biến đổi thuận cùng với các phép lấy liên hợp (@prop:tgi-inverse).
- Phép biến đổi biến tích chập vòng thành một tích từng phần tử (@thm:tgi-convolution). Với phép đệm số không đến độ dài $L + M - 1$, tích chập vòng cho tích chập tuyến tính (@prop:tgi-zero-padding), nên có thể nhân các đa thức và các số nguyên dài với $O(n \log n)$ phép toán.
- Đạo hàm phổ nhân $\tilde{c}_k$ với $ik$ (@prop:tgi-spectral-derivative). Với các hàm giải tích tuần hoàn, nó hội tụ theo cấp số nhân, so với $O(h^2)$ của sai phân trung tâm, nhưng nó khuếch đại nhiễu theo một thừa số cỡ $N$.
- Các hệ số Chebyshev của đa thức nội suy trên $n + 1$ điểm Chebyshev đến từ một FFT độ dài $2n$ của một dãy chẵn, một biến đổi côsin rời rạc (@def:tgi-dct, @prop:tgi-chebyshev-dct).
- Sai số làm tròn của FFT tăng như $u \log_2 N$ theo chuẩn 2, trong khi cận của tổng trực tiếp tăng như một lũy thừa của $N$; các sai số đo được tăng như $\log N$ và như $\sqrt{N}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega_{N}$ | căn đơn vị $e^{2\pi i/N}$ | @sec:tgi-interpolation |
| $F_{k}$ | biến đổi Fourier rời rạc không chuẩn hóa $\sum_j f_j \omega^{-jk}$ của các mẫu | @sec:tgi-interpolation |
| $\tilde{c}_{k}$ | hệ số Fourier rời rạc $F_k/N$ của các mẫu trên $N$ điểm | @sec:tgi-interpolation |
| $a \circledast b$ | tích chập vòng của hai vectơ độ dài $N$ | @sec:tgi-convolution |
