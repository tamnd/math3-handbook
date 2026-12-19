---
title: "Ghi chú"
source: content/N6-measure/11-change-of-variables-rn/notes.md
source_hash: "201b4267"
translator: agent
reviewed_by: ""
---

## Lịch sử

Victor Katz [@katz1982] kể lại lịch sử ban đầu của công thức. Leonhard Euler đã đổi hai biến của một tích phân kép vào năm 1769, và tìm ra thừa số mà ngày nay ta viết dưới dạng một định thức [@euler1769]. Joseph-Louis Lagrange đã tính lực hút của một ellipsoid vào năm 1773 bằng một tích phân bội ba, và chuyển sang tọa độ cầu [@lagrange1773]. Carl Gustav Jacob Jacobi đã nghiên cứu định thức của các đạo hàm riêng của $n$ hàm theo $n$ biến vào năm 1841, và chứng minh các tính chất chính của nó, trong đó có quy tắc nhân cho các ánh xạ hợp [@jacobi1841].

Jacob Schwartz đã đưa ra một chứng minh ngắn vào năm 1954, so sánh các khối lập phương nhỏ với ảnh của chúng và lấy bất đẳng thức ngược từ ánh xạ ngược [@schwartz1954]. Chứng minh trong @sec:cvar-theorem theo kế hoạch này, với định lý Radon-Nikodym thay cho các ước lượng trực tiếp. Arthur Sard đã chứng minh vào năm 1942 rằng các giá trị tới hạn của một ánh xạ lớp $C^k$ từ $\mathbb{R}^m$ vào $\mathbb{R}^n$ có độ đo không khi $k \ge \max(m - n + 1, 1)$ [@sard1942]. @thm:cvar-sard là trường hợp $m = n$, khi đó lớp $C^1$ là đủ. G4 (Đa tạp) chứng minh định lý Sard cho các ánh xạ trơn giữa các đa tạp (@thm:pou-sard), với các giá trị tới hạn của một ánh xạ trơn. @thm:cvar-sard trùng một phần với hai khái niệm này của G4. Nó là trường hợp của các ánh xạ lớp $C^1$ giữa các tập mở của $\mathbb{R}^n$, trong đó một điểm tới hạn là một điểm có $\det D\varphi = 0$. George Box và Mervin Muller đã tìm ra phương pháp của @prop:cvar-box-muller vào năm 1958 [@boxmuller1958]. Peter Lax đã chứng minh công thức vào năm 1999 cho các ánh xạ bằng ánh xạ đồng nhất ngoài một tập bị chặn và không cần là đơn ánh, với $\det D\varphi$ thay cho $|\det D\varphi|$ [@lax1999]. @exr:cvar-lax1999 kiểm tra công thức của ông trên đường thẳng.

## Đi tiếp từ đây

Trong Chương 12, độ đo Lebesgue và độ đo $\sigma$ trên mặt cầu là các ví dụ về độ đo Radon, và các phép quay giữ nguyên cả hai độ đo đó. Chương 13 mở rộng @thm:cvar-lipschitz-null cho độ đo Hausdorff: một ánh xạ Lipschitz với hằng số $L$ nhân $\mathcal{H}^s$ với nhiều nhất $L^s$ (@prop:haus-lipschitz). G4 (Đa tạp) lấy tích phân trên một đa tạp trong các bản đồ, và công thức đổi biến chứng tỏ rằng tích phân không phụ thuộc vào các bản đồ. P3 (Lý thuyết xác suất) dùng @prop:cvar-density cho mật độ của các hàm của vectơ ngẫu nhiên, và dùng tích phân Gauss cho phân phối chuẩn trong $\mathbb{R}^n$.

## Sách khác

Folland [@folland1999, Section 2.6] chứng minh định lý đổi biến bằng các khối lập phương nhỏ và ánh xạ ngược. Folland [@folland1999, Section 2.7] định nghĩa độ đo mặt bằng các nón, như trong @def:cvar-surface-measure, và chứng minh công thức tọa độ cực. Spivak [@spivak1965, Chapter 3] chứng minh công thức cho tích phân Riemann bằng một phân hoạch đơn vị, và chứng minh định lý Sard cho ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^n$.

Trong Mathlib [@mathlib2026], @thm:cvar-linear là `MeasureTheory.Measure.addHaar_image_linearMap`. Công thức đổi biến là `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`, cho một đơn ánh có đạo hàm tại mỗi điểm của một tập đo được. Tập không đi tới tập không theo `MeasureTheory.addHaar_image_eq_zero_of_differentiableOn_of_addHaar_eq_zero`, và `MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero` là @thm:cvar-sard. Công thức tọa độ cực trong mặt phẳng là `integral_comp_polarCoord_symm`, và `integral_gaussian` là tích phân Gauss trên đường thẳng. Thể tích của hình cầu là `InnerProductSpace.volume_ball` và `EuclideanSpace.volume_ball`. Độ đo trên mặt cầu là `MeasureTheory.Measure.toSphere`, và `MeasureTheory.integral_fun_norm_addHaar` là @eq:cvar-radial.
