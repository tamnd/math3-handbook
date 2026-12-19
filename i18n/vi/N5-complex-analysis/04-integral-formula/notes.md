---
title: Ghi chú
source: content/N5-complex-analysis/04-integral-formula/notes.md
source_hash: "0f12b380"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cauchy tìm ra công thức tích phân khi ông sống ở Turin. Trong một công trình trình bày trước Viện Hàn lâm Turin năm 1831, ông viết giá trị của một hàm bên trong một đường tròn dưới dạng một tích phân trên đường tròn [@cauchy1831]. Ông khai triển nhân $1/(\zeta - z)$ thành một chuỗi hình học như trong @thm:cif-analytic, và nhờ đó có được chuỗi lũy thừa của hàm. Ông dùng cận của tích phân để chặn các hệ số, như trong @thm:cif-estimates. Ông gọi phương pháp này là phép tính giới hạn, và áp dụng nó cho các chuỗi của cơ học thiên thể, nơi câu hỏi đặt ra là một chuỗi nhiễu loạn có hội tụ hay không.

Định lý nói rằng các hàm nguyên bị chặn là hằng mang tên Liouville, người đã dùng nó năm 1847 trong các bài giảng của ông về hàm tuần hoàn kép. Ghi chép các bài giảng này chỉ được Borchardt công bố năm 1880 [@borchardt1880]. Cauchy đã công bố phát biểu tổng quát từ năm 1844, nên cái tên chỉ là vấn đề thói quen. Phần lớn sách về giải tích phức chứng minh định lý cơ bản của đại số bằng @thm:cif-liouville, như trong @sec:cif-liouville.

Giacinto Morera chứng minh điều ngược lại của định lý Cauchy năm 1886, trong một ghi chú ngắn về một định lý cơ bản của lý thuyết hàm [@morera1886]. Weierstrass chứng tỏ năm 1880 rằng giới hạn của một chuỗi các hàm giải tích hội tụ đều trên mỗi tập compact là giải tích, với chuỗi các đạo hàm hội tụ tới đạo hàm [@weierstrass1880]. Trong cùng bài báo, ông đưa ra một chuỗi mà tổng của nó là một hàm giải tích trên một miền và là một hàm khác trên một miền khác, điều này cho thấy một công thức không nhất thiết định nghĩa một hàm giải tích duy nhất.

Chứng minh của @thm:cif-general-formula trong @sec:cif-general là của John Dixon [@dixon1971]. Các chứng minh trước đó của định lý Cauchy cho chu trình dùng lưới các hình vuông hoặc tôpô của miền, còn chứng minh của Dixon chỉ dùng công thức trên một đĩa và định lý Liouville. Việc dùng công thức hình thang trên một đường tròn để tính đạo hàm có từ ít nhất Lyness và Moler [@lynessmoler1967], những người đã nghiên cứu sai số chồng phổ. Trefethen và Weideman tổng quan về sự hội tụ nhanh của công thức hình thang cho các hàm dưới dấu tích phân tuần hoàn và giải tích, với tích phân Cauchy là một ví dụ chính [@trefethen2014].

## Đi tiếp từ đây

Chương 5 khai triển hai tích phân của @eq:cif-annulus thành một chuỗi Laurent và phân loại các điểm kỳ dị cô lập. Chương 6 biến công thức tổng quát thành định lý thặng dư. Chương 7 đếm các không điểm bằng nguyên lý acgumen và dùng @thm:cif-weierstrass để chứng minh định lý Hurwitz. Chương 8 xuất phát từ @prop:cif-mean-value và từ công thức Poisson của @exr:cif-poisson. Chương 9 chứng minh bổ đề Schwarz bằng nguyên lý môđun cực đại. Chương 10 dùng các ước lượng Cauchy để chứng minh định lý Montel về họ chuẩn tắc, bước chính hướng tới định lý ánh xạ Riemann. Chương 11 phát triển các ước lượng thành lý thuyết về hàm nguyên cấp hữu hạn, và Chương 12 dùng @thm:cif-weierstrass và @thm:cif-identity để định nghĩa các hàm gamma và zeta và để thác triển chúng. Công thức rời rạc của @sec:cif-computing là cơ sở của nhiều chương trình tính đạo hàm, không điểm và tích phân chu tuyến của các hàm giải tích.

## Sách khác

[@ahlfors1979, Chapter 4] chứng minh định lý Cauchy cho chu trình với điều kiện về chỉ số, và suy ra công thức tích phân, chuỗi Taylor và các tính chất địa phương của hàm giải tích. [@steinshakarchi2003, Chapter 2] đi tới công thức tích phân, định lý Liouville, định lý Morera và định lý đồng nhất chỉ trong vài trang, với định lý trên đĩa và các chu tuyến đơn giản. [@trefethen2014] cho nhiều ví dụ số về công thức hình thang trên đường tròn.

Trong Mathlib [@mathlib2026], công thức Cauchy trên một đĩa là `DiffContOnCl.two_pi_i_inv_smul_circleIntegral_sub_inv_smul`, và chuỗi lũy thừa trên một quả cầu là `DifferentiableOn.hasFPowerSeriesOnBall`, với chuỗi lũy thừa Cauchy của `hasSum_two_pi_I_cauchyPowerSeries_integral`. Ước lượng cho đạo hàm là `Complex.norm_deriv_le_of_forall_mem_sphere_norm_le`. Định lý Liouville là `Differentiable.apply_eq_apply_of_bounded`, dạng đa thức của nó là `Differentiable.exists_eq_polynomial_eval_of_isBigO_pow`, và định lý cơ bản của đại số là `Complex.exists_root`. Định lý Morera nằm trong `Complex.isConservativeOn_and_continuousOn_iff_isDifferentiableOn`, và định lý Weierstrass là `TendstoLocallyUniformlyOn.differentiableOn` cùng với `TendstoLocallyUniformlyOn.deriv`. Cấp của không điểm là `analyticOrderAt`, và định lý đồng nhất là `AnalyticOnNhd.eqOn_of_preconnected_of_frequently_eq`. Nguyên lý môđun cực đại là `Complex.eqOn_of_isPreconnected_of_isMaxOn_norm` và `Complex.norm_le_of_forall_mem_frontier_norm_le`.
