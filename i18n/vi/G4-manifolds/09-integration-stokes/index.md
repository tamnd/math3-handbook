---
title: Định hướng, tích phân và định lý Stokes
source: content/G4-manifolds/09-integration-stokes/index.md
source_hash: "c722303b"
translator: agent
reviewed_by: ""
---

Một dạng bậc cao nhất trên một đa tạp có thể lấy tích phân được, khi đa tạp có một định hướng: một chiều quay tương thích tại mọi điểm của nó. Mặt cầu có một định hướng, còn dải Möbius thì không. Trên một đa tạp có biên đã định hướng, tích phân của $d\omega$ trên đa tạp bằng tích phân của $\omega$ trên biên của nó. Đây là định lý Stokes. @fig:stk-opening minh họa ba ý tưởng: một pháp tuyến quay trở lại bị đảo ngược, một pháp tuyến hướng ra ngoài, và một biên với mũi tên của nó.

::: figure fig:stk-opening {fig=g4-stk-opening width=1.0}
Định hướng và biên. (a) Dải Möbius, với một pháp tuyến đơn vị được mang đi một vòng quanh đường tròn ở giữa. Nó quay trở lại thành vectơ đối của chính nó. (b) Mặt cầu $S^2$ với pháp tuyến hướng ra ngoài tại một vài điểm và một đường tròn nhỏ quay ngược chiều kim đồng hồ khi nhìn từ bên ngoài. (c) Đĩa đóng với đường tròn biên của nó được đi theo ngược chiều kim đồng hồ, pháp tuyến hướng ra ngoài đứng trước và tiếp tuyến đứng sau.
:::

Mục 9.1 định hướng các không gian vectơ và các đa tạp, bằng các bản đồ có ánh xạ chuyển với định thức Jacobi dương. Các mặt cầu và các mặt xuyến là định hướng được, dải Möbius thì không, và $\mathbb{R}P^n$ định hướng được đúng khi $n$ lẻ. Mục 9.2 chỉ ra rằng một định hướng cũng chính là một dạng thể tích, sai khác một thừa số dương. Mục này dựng phủ kép định hướng và định hướng biên của một đa tạp theo quy tắc “pháp tuyến hướng ra ngoài đứng trước”. Mục 9.3 chứng minh rằng mỗi siêu mặt compact của $\mathbb{R}^n$ là định hướng được và tách $\mathbb{R}^n$ thành hai phần, bằng phép đếm modulo $2$ của Chương 4.

Mục 9.4 lấy tích phân các dạng. Trong một bản đồ, tích phân của một dạng là tích phân của N2 kèm theo một dấu, và một phân hoạch đơn vị dán các bản đồ lại với nhau. Mặt cầu có diện tích $4\pi$, và mặt xuyến có diện tích $4\pi^2 R r$. Mục 9.5 chứng minh định lý Stokes trong một nửa không gian bằng định lý cơ bản của giải tích, và trong trường hợp tổng quát bằng các bản đồ. Từ đó suy ra dạng diện tích của $S^2$ không khớp. Mục 9.6 suy ra các định lý Green, Gauss và Stokes của N2. Mục 9.7 dựng dạng thể tích của một mêtric Riemann, độ phân kỳ và toán tử Laplace, cùng với định lý divergence trên một đa tạp. Mục 9.8 đọc phép chứng minh định lý Gauss-Bonnet của G3 như định lý Stokes cho một dạng trên mặt.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một đa tạp có định hướng được hay không, bằng các bản đồ, bằng một dạng thể tích hoặc bằng một nhóm tác động lên một phủ;
- tìm định hướng biên của một đĩa, một hình vành khăn, một hình trụ và một quả cầu;
- chứng minh rằng các siêu mặt compact của $\mathbb{R}^n$ là định hướng được và tách $\mathbb{R}^n$;
- lấy tích phân các dạng trên các đa tạp và đa tạp con đã định hướng, trong các bản đồ và với một phân hoạch đơn vị;
- phát biểu và chứng minh định lý Stokes, và dùng nó để chỉ ra rằng một dạng đóng không khớp;
- suy ra các định lý Green, Gauss và Stokes của giải tích vectơ từ một định lý duy nhất;
- tính thể tích, độ phân kỳ và toán tử Laplace trên các đa tạp Riemann, và dùng định lý divergence cùng các công thức Green;
- kiểm tra bằng số cả hai vế của định lý Stokes, bằng cầu phương trong các bản đồ.

## Kiến thức cần có

Chương 8: các dạng trên đa tạp, kéo lùi, đạo hàm ngoài và công thức Cartan. Chương 4: phân hoạch đơn vị và bậc modulo $2$. Chương 7: mêtric Riemann và gradient. Từ N2, định lý đổi biến và các định lý Green, Gauss và Stokes. Từ G3, định lý Gauss-Bonnet địa phương và toàn cục, cho @sec:stk-link-g3.
