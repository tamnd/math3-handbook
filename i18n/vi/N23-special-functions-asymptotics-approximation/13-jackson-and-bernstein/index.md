---
title: "Các định lý của Jackson và Bernstein"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/index.md
source_hash: "7ccfd89e"
translator: agent
reviewed_by: ""
---

Lấy hai hàm liên tục trên $[-1, 1]$, chẳng hạn $|x|$ và $|x|^3$. Theo định lý Weierstrass, gần cả hai hàm đều có những đa thức tốt. Nhưng đa thức tốt nhất bậc 32 có sai số $0.0087$ đối với $|x|$ và $0.000018$ đối với $|x|^3$. Nếu ta tăng gấp đôi bậc, sai số thứ nhất giảm khoảng 2 lần và sai số thứ hai giảm khoảng 8 lần. Cả hai hàm đều có một điểm đặc biệt, là điểm 0. Điều mà các đa thức cảm nhận được là số đạo hàm tại điểm đó. @fig:jkbn-rates cho thấy các sai số này và các sai số của hai hàm khác.

::: figure fig:jkbn-rates {fig=n23-jkbn-rates width=0.9}
Các sai số tốt nhất $E_n(f)$ với mười số chẵn $n$ từ 2 đến 32, trên các thang lôgarit. Hai đường thoải có tốc độ $n^{-1}$ ứng với $|x|$ (phía trên) và $\sqrt{1 - x}$ (phía dưới), còn đường dốc có tốc độ $n^{-3}$ ứng với $|x|^3$. Đường cong nét đứt ứng với $\frac{1}{1 + 25x^2}$. Đường cong này bắt đầu ở phía trên mọi đường khác và cắt hai đường đầu tiên ở gần $n = 17$ và $n = 20$.
:::

Chương này làm cho mối liên hệ ấy trở nên chính xác. Hàm càng trơn thì các sai số tốt nhất của nó giảm càng nhanh (Jackson). Ngược lại, tốc độ giảm của các sai số cho biết hàm trơn đến mức nào (Bernstein). Đối với các hàm trên một đường tròn, hai khẳng định này khớp với nhau, không có khe hở nào. Chiều ngược lại cần một bất đẳng thức riêng: một đa thức lượng giác bậc $n$ có các giá trị trong $[-1, 1]$ thì có độ dốc nhiều nhất là $n$.

Ở hai đầu của một đoạn, tình hình thay đổi, và đối với các hàm chỉnh hình thì các sai số giảm như một cấp số nhân. Ở cuối chương ta trở lại với $|x|$. Các sai số là $\frac\beta n$, sai khác những số hạng nhỏ hơn, với một số $\beta = 0.28017$ mà ta không tìm thấy công thức nào cho nó.

## Mục tiêu

Sau chương này bạn có thể:

- nói được các đa thức Bernstein hội tụ nhanh đến đâu, và vì sao không độ trơn nào giúp chúng vượt quá $\frac1n$;
- đo độ trơn bằng môđun liên tục bậc nhất và bậc hai, và làm trơn một hàm bằng các trung bình Steklov;
- chứng minh các cận của Favard và Jackson, và dùng chúng trên một đường tròn và trên một đoạn;
- chặn đạo hàm của một đa thức bằng các bất đẳng thức của Bernstein và Markov;
- tìm độ trơn của một hàm từ tốc độ của các sai số tốt nhất của nó;
- tìm tốc độ đối với một hàm chỉnh hình từ điểm kỳ dị gần nhất của nó;
- chỉ ra rằng một số phương pháp tuyến tính có một tốc độ tốt nhất, và rằng các sai số tốt nhất có thể giảm chậm tùy ý;
- chứng minh rằng $E_n(|x|)$ có cỡ $\frac1n$, và nói được người ta biết những gì về hằng số Bernstein.

## Kiến thức cần có

Từ Chương 12 bạn cần các số $E_n(f)$, sự tồn tại của một xấp xỉ tốt nhất (@prop:chba-existence) và cận dưới với các dấu xen kẽ (@prop:chba-lower-bound). Không chứng minh nào trong phần bài học dùng đến các Chương 1 đến 11.

Từ N1 bạn cần các đa thức Bernstein (@def:bernstein-polynomial) cùng với các mômen của chúng (@lem:fs-bernstein-moments), công thức Taylor với phần dư dạng Peano (@thm:taylor-peano) và định lý Rolle (@thm:rolle). Từ N3 bạn cần môđun liên tục (@def:mcont-modulus) và các đa thức $T_n$ (@def:sw-chebyshev-polynomial). Từ N6 bạn cần các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous). Các hàm này là tích phân của đạo hàm của chúng (@thm:ldiff-ftc). Từ N8 bạn cần nhân Fejér (@prop:fejr-fejer-formula), đẳng thức Parseval (@thm:ltwo-parseval-fejer) và sự hội tụ của các trung bình Fejér. Phần về các hàm chỉnh hình dùng chuỗi Laurent (@thm:laur-laurent), nguyên lý cực đại (@cor:cif-maximum-boundary) và định lý đồng nhất (@thm:cif-identity) từ N5.

Các hàm có giá trị thực, trừ khi ta nói khác, và $\lVert f \rVert$ là giá trị lớn nhất của $|f|$ trên miền xác định. Một hàm trên đường tròn là một hàm trên $\mathbb{R}$ có chu kỳ $2\pi$. Ta viết $E_n(f)$ cho khoảng cách từ $f$ đến $\mathcal{P}_n$ trên $[-1, 1]$, và $E_n^*(f)$ cho khoảng cách đến các đa thức lượng giác bậc nhiều nhất là $n$. Các số $n$ là số nguyên.
