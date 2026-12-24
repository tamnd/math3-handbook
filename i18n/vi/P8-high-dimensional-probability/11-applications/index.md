---
title: "Ứng dụng: ước lượng ma trận hiệp phương sai và khôi phục vectơ thưa"
source: content/P8-high-dimensional-probability/11-applications/index.md
source_hash: "57841deb"
translator: agent
reviewed_by: ""
---

Một mẫu gồm $N$ điểm trong $\mathbb{R}^n$ chỉ cho thấy một phần hình dạng của một phân phối. @fig:aps-opening có ba mẫu của một vectơ Gauss trong mặt phẳng. Số $N$ phải lớn đến mức nào, nếu $n$ lớn và hình dạng phải đúng theo mọi hướng?

::: figure fig:aps-opening {fig=p8-aps-opening width=0.9 panels=3}
Đường elip $\langle x, \Sigma^{-1} x \rangle = 4$ của một vectơ Gauss trong mặt phẳng (nét đứt), và cùng đường elip đó cho ma trận $\Sigma_N$ của một mẫu (nét liền). Các chấm là mẫu. (a) $N = 5$. (b) $N = 20$. (c) $N = 200$. Các chấm nằm ngoài khung không được vẽ.
:::

Trong câu hỏi thứ hai của chương, số dữ liệu ít hơn số ẩn. Ta biết $m$ phép đo tuyến tính của một vectơ trong $\mathbb{R}^n$, và $m$ nhỏ hơn $n$ nhiều. Nếu vectơ có ít tọa độ khác $0$ thì một quy hoạch lồi tìm được vectơ đó từ các phép đo.

Cả hai câu trả lời đều dùng một ma trận có các hàng ngẫu nhiên độc lập, và ma trận này gần như giữ nguyên độ dài của các vectơ trong một tập. Với câu hỏi thứ nhất, tập này là toàn bộ mặt cầu. Với câu hỏi thứ hai, tập này là một phần nhỏ của mặt cầu, và định lý Gordon đổi độ rộng của phần này thành một số phép đo đủ dùng.

## Mục tiêu

Sau chương này bạn có thể:

- cho biết bao nhiêu mẫu là đủ để tìm một ma trận hiệp phương sai, với các vectơ dưới Gauss và với các vectơ bị chặn;
- chặn sai số của thành phần chính thứ nhất bằng khe giữa các giá trị riêng;
- mô tả việc khôi phục chính xác một vectơ bằng một nón lồi và hạt nhân của một ma trận;
- đếm số phép đo Gauss đủ dùng cho các vectơ thưa và cho các ma trận hạng thấp;
- chứng minh tính đẳng cự hạn chế của một ma trận ngẫu nhiên và dùng tính chất này cho mọi vectơ thưa cùng một lúc;
- chặn độ lớn của một lát cắt ngẫu nhiên của một tập bị chặn, và chặn sai số của một phép khôi phục có nhiễu;
- tính nghiệm có chuẩn $\ell^1$ nhỏ nhất.

## Kiến thức cần có

Chương 1: @prop:sgv-norm, @sec:sgv-psi1, @lem:sgv-product, @eq:sgv-bernstein-weights. Chương 2: @sec:rvd-isotropic, @def:rvd-sub-gaussian, @prop:rvd-product, @ex:rvd-basis. Chương 5: @thm:lsi-herbst, @thm:lsi-poincare. Chương 6: @prop:rmn-volume, @eq:rmn-net-symmetric, @ex:rmn-coupon, @cor:rmn-isometry, @thm:rmn-davis-kahan. Chương 7: @cor:mci-expectation, @eq:mci-effective-rank. Chương 8: @thm:gcp-sudakov-fernique, @thm:gcp-gaussian-matrix, @prop:gcp-width, @prop:gcp-width-table, @thm:gcp-escape, @exr:gcp-sparse. A1: @thm:spectral-real, @thm:norm-sigma. A2: @cor:man-weyl. P1: @thm:union-bound.

Các vectơ là vectơ cột, $\lvert x \rvert$ là độ dài Euclid, và $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$. Chuẩn của một ma trận là giá trị kỳ dị lớn nhất của ma trận đó. Giá của $x$ là $\{ i : x_i \ne 0 \}$, và $x$ là $s$-thưa nếu giá của $x$ có nhiều nhất $s$ phần tử. Như trong Chương 8, $a_k$ là kỳ vọng của độ dài của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$, nên $\sqrt{k - 1} \le a_k \le \sqrt k$. Các chương trình nằm trong `examples/P8/recovery/`.
