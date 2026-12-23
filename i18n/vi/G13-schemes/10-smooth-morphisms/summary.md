---
title: "Tóm tắt"
source: content/G13-schemes/10-smooth-morphisms/summary.md
source_hash: "1ab3b4b5"
translator: agent
reviewed_by: ""
---

- Môđun $\Omega_{B/A}$ có các phần tử sinh $db$, và nó biểu diễn các phép suy dẫn của $B$ trên $A$. Với $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$, nó là đối hạt nhân của ma trận các đạo hàm (@prop:smo-jacobian).
- Hai dãy khớp tính các vi phân cho $A \to B \to C$ và cho một thương $C = B/J$ (@thm:smo-sequences). Với một mở rộng hữu hạn sinh $K/k$ mà $k$ hoàn chỉnh, $\dim\Omega_{K/k}$ là bậc siêu việt (@prop:smo-fields).
- Các môđun dán lại thành bó $\Omega_{X/S}$, bó đối pháp của đường chéo (@prop:smo-affine-sheaf). Trên $\mathbb{P}^n$, dãy Euler tính bó này (@thm:smo-euler).
- Một cấu xạ là trơn nếu về mặt địa phương nó được cho bởi $r$ phương trình với $n$ biến, với một định thức con cỡ $r \times r$ khả nghịch. Khi đó $\Omega_{X/S}$ là tự do địa phương hạng $n - r$ (@prop:smo-locally-free).
- Trên một trường, trơn có nghĩa là hạng của $\Omega$ bằng số chiều. Trơn kéo theo chính quy, và trên một trường hoàn chỉnh chiều ngược lại đúng (@thm:smo-regular). Đường cong $y^2 = x^p - t$ là chính quy và không trơn (@ex:smo-regular-not-smooth).
- Étale có nghĩa là trơn với số chiều tương đối $0$. Về mặt địa phương, một cấu xạ trơn là étale trên một không gian afin (@thm:smo-etale-local).
- Tính nâng qua các phép làm dày cấp một đặc trưng cho ba loại cấu xạ. Với cấu xạ trơn có các phép nâng địa phương, với cấu xạ không phân nhánh có nhiều nhất một phép nâng, và với cấu xạ étale có đúng một phép nâng (@thm:smo-lifting). Bổ đề Hensel là một hệ quả (@cor:smo-hensel).
- Bó chính tắc là $\omega_X = \det\Omega_X$. Với một siêu mặt trơn bậc $d$ trong $\mathbb{P}^n$, nó là $\mathcal{O}(d - n - 1)$ (@cor:smo-hypersurface).
- Trên $\mathbb{C}$, các cấu xạ trơn của các lược đồ trơn là các ánh xạ đại số đồng thời là các phép ngập của các đa tạp (@prop:smo-submersion).
- Ta tìm các số nguyên tố xấu của một đường cong phẳng bằng các kết thức (@alg:smo-bad-primes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A[\varepsilon]$ | các số đối ngẫu $A[x]/(x^2)$ | @sec:smo-opening |
| $\Omega_{B/A}$, $d$ | môđun các vi phân Kähler cùng với phép suy dẫn của nó | @sec:smo-kaehler |
| $\Omega_{X/S}$ | bó các vi phân của $X$ trên $S$ | @sec:smo-sheaf |
| $\mathcal{I}/\mathcal{I}^2$ | bó đối pháp của một phép nhúng đóng | @sec:smo-sheaf |
| $\det\mathcal{E}$ | lũy thừa ngoài cao nhất của một bó tự do địa phương | @sec:smo-canonical |
| $\omega_{X/S}$, $\omega_X$ | bó chính tắc | @sec:smo-canonical |
| $K_X$ | một ước chính tắc | @sec:smo-canonical |
