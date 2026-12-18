---
title: Arnoldi và Lanczos
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/index.md
source_hash: "742c0a6d"
translator: agent
reviewed_by: ""
---

@fig:arn-opening cho thấy 30 bước của quá trình Lanczos tìm được cả hai đầu phổ của một ma trận thưa cấp 10,000 như thế nào.

::: figure fig:arn-opening {fig=c3-arn-opening width=0.85}
Các giá trị Ritz của $k$ bước Lanczos cho ma trận 5 điểm của lưới $100 \times 100$, $n = 10{,}000$, với $k = 1, \dots, 30$, từ một vectơ ban đầu có các phần tử giả ngẫu nhiên. Phổ lấp đầy $[0.0019, 7.9981]$, được đánh dấu ở bên phải. Chấm rỗng ngay sau bước 30 đánh dấu thương Rayleigh của phương pháp lũy thừa sau 30 phép nhân.
:::

A2 đã giới thiệu không gian con Krylov và hệ thức Arnoldi. Chương này dùng chúng để tìm một vài trị riêng của một ma trận thưa lớn. Quá trình Arnoldi dựng một cơ sở trực chuẩn của không gian con Krylov, và thủ tục Rayleigh-Ritz lấy các trị riêng của một ma trận nhỏ làm các ước lượng. Với một ma trận đối xứng, ma trận nhỏ là ma trận ba đường chéo, hệ thức truy hồi có ba số hạng, và ma trận nhỏ cho một công thức cầu phương Gauss. Các đa thức Chebyshev giải thích vì sao các đầu phổ đến trước. Trong dấu phẩy động, các vectơ Lanczos mất tính trực giao, và lý thuyết của Paige cho biết điều đó xảy ra thế nào. Các lần khởi động lại giữ cho bộ nhớ nhỏ. Các chương trình nằm trong `examples/C3/krylov/`.

## Mục tiêu

Sau chương này bạn có thể:

- chạy quá trình Arnoldi, chứng minh hệ thức Arnoldi, và đếm chi phí của $k$ bước;
- tính các giá trị Ritz và phần dư của chúng, và chứng minh rằng đa thức đặc trưng của $H_k$ là đa thức monic tốt nhất;
- suy ra hệ thức truy hồi Lanczos và đọc nó như một hệ thức truy hồi của các đa thức trực giao và như một công thức Gauss;
- chặn sai số của giá trị Ritz lớn nhất bằng một đa thức Chebyshev, và giải thích vì sao các đầu phổ hội tụ trước;
- giải thích sự mất tính trực giao trong dấu phẩy động và chọn một cách trực giao hóa lại;
- khởi động lại quá trình Arnoldi một cách ẩn, và tìm các trị riêng bên trong bằng phép dịch và nghịch đảo.

## Kiến thức cần có

Từ A2: [[krylov-subspace|không gian con Krylov]] (@def:nla-krylov-subspace), hệ thức Arnoldi (@prop:nla-arnoldi), [[hessenberg-matrix|các ma trận Hessenberg]] và bước QR (@thm:nla-qr-step). Cũng từ A2: định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), và định lý Courant-Fischer cùng tính đan xen Cauchy (@thm:man-courant-fischer, @cor:man-interlacing). Từ A1: [[rayleigh-quotient|thương Rayleigh]] và quá trình Gram-Schmidt. Từ C1: [[power-method|phương pháp lũy thừa]] và tốc độ của nó (@thm:evc-power-rate), [[inverse-iteration|phép lặp nghịch đảo]]. Cũng từ C1: [[orthogonal-polynomial|các đa thức trực giao]] và hệ thức truy hồi của chúng (@thm:bap-three-term), [[gaussian-quadrature|cầu phương Gauss]] (@def:qdr-gauss), các đa thức Chebyshev (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside), [[tridiagonal-matrix|các ma trận ba đường chéo]] và [[discrete-laplacian|toán tử Laplace rời rạc]] (@prop:itm-laplacian-eigen).
