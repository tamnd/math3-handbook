---
title: Quá trình khuếch tán, toán tử sinh và công thức Feynman-Kac
source: content/P6-stochastic-calculus/12-feynman-kac/index.md
source_hash: "bb8bf557"
translator: agent
reviewed_by: ""
---

Một quỹ đạo Brown trên $[0, 1]$ ở phía trên $0$ trong một tỉ lệ ngẫu nhiên $A_1$ của thời gian, và $A_1$ có luật arcsin. Năm 1949, Mark Kac suy ra luật này bằng cách giải một phương trình vi phân thường. Ý tưởng của ông là: một trung bình trên các quỹ đạo của một quá trình khuếch tán là nghiệm của một phương trình đạo hàm riêng, và một nghiệm của phương trình là một trung bình trên các quỹ đạo. Chương này chứng minh ý tưởng đó ở các dạng chính của nó.

::: figure fig:fkac-arcsine {fig=p6-fkac-arcsine width=0.75}
Mật độ arcsin $1/(\pi \sqrt{a(1 - a)})$ trên $(0, 1)$, với giá trị nhỏ nhất $2/\pi$ tại $a = \frac12$. Khối lượng $0.2048$ trên $[0, 0.1]$ được tô đậm, và khối lượng $0.0638$ trên $[0.45, 0.55]$ được tô nhạt.
:::

Một quá trình khuếch tán $dX = b(X) \, dt + \sigma(X) \, dB$ có một toán tử sinh $\mathcal{L}$, một toán tử vi phân cho biết $f(X_t)$ thay đổi trung bình như thế nào (Mục 12.2). Trung bình $\mathbb{E}_x f(X_t)$ là nghiệm của phương trình lùi $\partial_t u = \mathcal{L} u$ (Mục 12.3), và khi có một thế $V$, trung bình $\mathbb{E}_x[e^{-\int_0^t V(X_s) \, ds} f(X_t)]$ là nghiệm của $\partial_t u = \mathcal{L} u - V u$. Đây là công thức Feynman-Kac, cột mốc của cuốn sách (Mục 12.4). Mục 12.5 dùng nó để tìm luật arcsin, và Mục 12.6 giải bài toán Dirichlet bằng các thời điểm thoát. Mục 12.7 biến các trung bình này thành một nửa nhóm trên $C_0$, mà đối ngẫu của nó, phương trình Fokker-Planck, cho biết các mật độ thay đổi ra sao. Mục 12.8 tìm các phân phối bất biến, lấy mẫu trong một giếng thế đôi, và cho một quá trình khuếch tán chạy ngược thời gian, ý tưởng đứng sau các mô hình dựa trên hàm điểm. Mục Liên kết (Mục 12.9) viết công thức dưới dạng một công thức tích cho các nửa nhóm.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán tử sinh của một khuếch tán Itô và dùng công thức Dynkin với các thời điểm dừng;
- chứng minh rằng một nghiệm trơn bị chặn của phương trình lùi là một trung bình trên các quỹ đạo;
- phát biểu và chứng minh công thức Feynman-Kac, và giải ví dụ bậc hai bằng một nghiệm dự đoán dạng Gauss;
- suy ra luật arcsin từ công thức, như Kac đã làm;
- giải bài toán Dirichlet và tính các thời gian thoát trung bình bằng chuyển động Brown;
- chứng tỏ rằng nửa nhóm của một quá trình khuếch tán là một nửa nhóm Feller, và suy ra phương trình Fokker-Planck;
- tìm các phân phối bất biến, lấy mẫu từ chúng bằng phương trình Langevin, và viết phương trình đảo thời gian của một quá trình khuếch tán.

## Kiến thức cần có

Từ Chương 2: tích phân và phép đẳng cự của nó (@thm:itoi-integral, @cor:itoi-isometry). Từ Chương 3: công thức Itô và dạng có thời gian của nó, quy tắc tích và các đa thức không-thời gian (@thm:itof-ito, @cor:itof-time, @thm:itof-product, @eq:itof-space-time). Từ Chương 5: nghiệm mạnh (@def:ssde-strong-solution, @eq:ssde-lipschitz, @thm:ssde-existence), bổ đề Grönwall (@lem:ssde-gronwall), các mômen và luồng (@prop:ssde-moments, @thm:ssde-flow), tính Markov (@eq:ssde-semigroup, @prop:ssde-feller, @thm:ssde-markov), tiêu chuẩn Khasminskii (@thm:ssde-khasminskii) và các phương trình tuyến tính (@prop:ssde-ou, @eq:ssde-gbm-equation). Từ Chương 6: nghiệm yếu (@def:wsol-weak-solution). Từ N6: các định lý hội tụ (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-vitali, @thm:mct-parameter-derivative), định lý π-λ (@thm:salg-pi-lambda) và định lý Fubini (@thm:fub-fubini). Từ N3: định lý Weierstrass và dạng lượng giác của nó (@thm:sw-weierstrass, @cor:sw-trigonometric). Từ P3: tính co giãn và các số gia của chuyển động Brown (@thm:brown-invariance, @prop:brown-increments). Từ P4: dừng tùy chọn (@thm:ctm-optional-stopping), thời điểm chạm (@prop:ctm-hitting-times), tính Markov mạnh (@thm:ctm-strong-markov), công thức Dynkin cho chuyển động Brown (@thm:ctm-dynkin), sự thoát khỏi một khoảng (@eq:ctm-exit-transform) và luật arcsin (@prop:dnsk-arcsine). Mục Liên kết dùng N12 (@thm:ston-trotter).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường, và $B$ là một chuyển động Brown $m$ chiều đối với $(\mathcal{F}_t)$. Với một ma trận $\sigma$, ta viết $\lvert \sigma \rvert = (\sum_{ij} \sigma_{ij}^2)^{1/2}$, và $a = \sigma \sigma^T$. $C^2_c$ là lớp các hàm $C^2$ có giá compact, và $C^2_b$ là lớp các hàm $C^2$ bị chặn có các đạo hàm cấp một và cấp hai bị chặn. $C^{1,2}$ là lớp các hàm của $(t, x)$ có đạo hàm liên tục cấp một theo $t$ và các đạo hàm liên tục đến cấp hai theo $x$. $\varphi$ và $\Phi$ là mật độ và hàm phân phối của phân phối chuẩn tắc.
