---
title: "Nghiệm chuỗi, điểm kỳ dị chính quy và phương trình Bessel"
source: content/N4-ordinary-differential-equations/06-series-solutions/index.md
source_hash: "a6fde0de"
translator: agent
reviewed_by: ""
---

Gõ vào một mặt trống và gảy một sợi dây, chúng nghe khác nhau ngay cả khi cùng cao độ. Sợi dây có các họa âm ở hai, ba và bốn lần tần số thấp nhất của nó. Mặt trống có các họa âm ở $1.593$, $2.136$ và $2.295$ lần tần số thấp nhất của nó, và các số này là tỉ số giữa các không điểm của các hàm trong @fig:frob-opening. Đó là các hàm Bessel, nghiệm của một phương trình có hệ số biến thiên mà không hàm sơ cấp nào giải được.

::: figure fig:frob-opening {fig=n4-frob-opening width=1.0}
Ba dạng dao động của một mặt trống tròn, nhìn từ trên xuống: dạng dao động thấp nhất $J_0(j_{0,1} r)$ (trái), dạng dao động $J_1(j_{1,1} r) \cos\theta$ (giữa) và dạng dao động $J_0(j_{0,2} r)$ (phải), trên đĩa đơn vị. Hai sắc độ đánh dấu nơi màng ở trên và ở dưới vị trí nghỉ của nó tại một thời điểm, và các đường là các đường nút, nơi màng đứng yên. Đường tròn nút bên trong của dạng dao động bên phải có bán kính $j_{0,1}/j_{0,2} = 0.4357$.
:::

Chương này giải các phương trình tuyến tính cấp hai bằng chuỗi lũy thừa. Tại một điểm thường, các hệ số giải tích, và các nghiệm là các chuỗi lũy thừa mà hệ số được suy ra từ một hệ thức truy hồi. Một chứng minh bằng chuỗi trội cho thấy các chuỗi hội tụ xa đúng như chuỗi của các hệ số. Phương trình Legendre, phương trình Hermite và phương trình Airy thuộc loại này, và hai phương trình đầu có các nghiệm đa thức với những giá trị đặc biệt của một tham số, với một tính trực giao mà Chương 8 đặt vào một lý thuyết tổng quát.

Tại một điểm kỳ dị chính quy, phương trình gần với một phương trình Euler-Cauchy, và các nghiệm là một lũy thừa $t^r$ nhân với một chuỗi, trong đó $r$ là một nghiệm của phương trình chỉ số. Đó là phương pháp Frobenius. Khi hai nghiệm của phương trình chỉ số sai khác một số nguyên, nghiệm thứ hai có thể cần một logarit. Phương trình Bessel là ví dụ chính: các nghiệm $J_\nu$ của nó đến từ phương pháp này cùng với hàm gamma, và các nghiệm thứ hai $Y_n$ với cấp nguyên chứa một logarit. Mục cuối đếm các không điểm của $J_\nu$ bằng định lý so sánh Sturm, phát biểu độ lớn của $J_\nu$ khi $x$ lớn, và tìm các âm của mặt trống.

## Mục tiêu

Sau chương này bạn có thể:

- tìm hệ thức truy hồi cho nghiệm chuỗi lũy thừa tại một điểm thường, và chứng minh rằng chuỗi hội tụ ở nơi các hệ số hội tụ;
- giải phương trình Legendre, phương trình Hermite và phương trình Airy bằng chuỗi, và suy ra công thức Rodrigues và tính trực giao của các đa thức Legendre;
- phân loại các điểm kỳ dị thành chính quy hoặc không chính quy, và tìm phương trình chỉ số và các số mũ;
- chứng minh định lý Frobenius, và tìm dạng của nghiệm thứ hai khi các số mũ sai khác một số nguyên;
- suy ra chuỗi của các hàm Bessel, các hệ thức truy hồi của chúng và $J_{1/2}$, và tính $J_n$ bằng hệ thức truy hồi đi xuống;
- chứng tỏ rằng $J_\nu$ có vô hạn không điểm đan xen với các không điểm của $J_{\nu+1}$, và tính các âm của một mặt trống.

## Kiến thức cần có

Từ N1, bạn cần chuỗi lũy thừa và bán kính hội tụ của chúng, chuỗi nhị thức và hàm gamma, với $\Gamma(s + 1) = s\Gamma(s)$ và $\Gamma(\frac12) = \sqrt{\pi}$. Từ A2, bạn cần tích trong và các cơ sở trực giao. Chương 3 đã cho tính duy nhất (@thm:exu-picard-lindelof), và Chương 5 đã cho định thức Wronski, phương pháp hạ bậc và phương trình Euler-Cauchy (@prop:lvar-reduction, @prop:lvar-euler-cauchy), cùng với dạng chuẩn tắc của @exr:lvar-normal-form.
