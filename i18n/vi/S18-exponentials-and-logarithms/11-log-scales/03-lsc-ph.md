---
title: Axit và độ pH
source: content/S18-exponentials-and-logarithms/11-log-scales/03-lsc-ph.md
source_hash: "ffdd6330"
translator: agent
reviewed_by: ""
---

Nước chanh có vị chua vì nó chứa nhiều ion hiđrô, những hạt $\mathrm{H}^+$ làm cho một chất lỏng có tính axit. Các nhà hóa học đếm chúng theo mol trên lít (mol/L). Ta viết $[\mathrm{H}^+]$ cho nồng độ này. Trong nước chanh, $[\mathrm{H}^+]$ vào khoảng $0.005$ mol/L. Trong nước tinh khiết ở 25 °C nó là $10^{-7}$ mol/L, và trong nước tẩy gia dụng nó vào khoảng $3 \cdot 10^{-13}$ mol/L. Các giá trị này trải dài hơn 10 bậc độ lớn, và phần lớn chúng là những số nhỏ có nhiều chữ số 0. Một lôgarit biến chúng thành những số từ 0 đến 14.

## Định nghĩa

::: definition def:lsc-ph (pH)
Cho $[\mathrm{H}^+]$ là nồng độ ion hiđrô của một dung dịch, tính bằng mol/L. **Độ pH** của dung dịch là
$$ \mathrm{pH} = -\log [\mathrm{H}^+]. $$
:::

Dấu trừ làm cho các giá trị thông thường là số dương. Theo @prop:logd-cancel, định nghĩa này giống như
$$ [\mathrm{H}^+] = 10^{-\mathrm{pH}}. $$
Vậy nước tinh khiết có $\mathrm{pH} = -\log 10^{-7} = 7$, và nước chanh có $\mathrm{pH} = -\log 0.005 \approx 2.3$. Một dung dịch có $\mathrm{pH} < 7$ có tính axit, và một dung dịch có $\mathrm{pH} > 7$ có tính bazơ. @fig:lsc-ph-scale cho thấy các giá trị đã làm tròn của một số chất lỏng.

::: figure fig:lsc-ph-scale {fig=s18-lsc-ph-scale width=1}
Thang pH với các giá trị đã làm tròn. Dưới mỗi vạch thứ hai là nồng độ $[\mathrm{H}^+] = 10^{-\mathrm{pH}}$ tính bằng mol/L. Các axit nằm bên trái 7 và các bazơ nằm bên phải.
:::

::: proposition prop:lsc-ph-step (Một bước là một thừa số 10)
Nếu độ pH của một dung dịch giảm $d$, thì $[\mathrm{H}^+]$ được nhân với $10^d$. Đặc biệt, một dung dịch có pH 3 có số ion hiđrô trong mỗi lít gấp 10 lần một dung dịch có pH 4, và gấp 100 lần một dung dịch có pH 5.
:::

::: proof
Cho độ pH đổi từ $p$ thành $p - d$. Nồng độ đổi từ $10^{-p}$ thành $10^{-(p - d)} = 10^{-p} \cdot 10^{d}$, theo các quy tắc lũy thừa (@thm:rexp-laws).
:::

::: example ex:lsc-blood (Máu và cà phê)
Máu có độ pH khoảng 7,4, và cơ thể giữ nó trong khoảng từ 7,35 đến 7,45. Cà phê có độ pH khoảng 5. Tìm $[\mathrm{H}^+]$ của mỗi chất, rồi so sánh.

Với máu, $[\mathrm{H}^+] = 10^{-7.4} \approx 4.0 \cdot 10^{-8}$ mol/L. Với cà phê, $[\mathrm{H}^+] = 10^{-5}$ mol/L. Tỉ số là $10^{7.4 - 5} = 10^{2.4} \approx 250$. Một tách cà phê có nồng độ ion hiđrô gấp khoảng 250 lần máu, dù hai độ pH chỉ chênh nhau 2,4.
:::

::: example ex:lsc-ocean (Đại dương có tính axit hơn)
Bề mặt các đại dương có độ pH khoảng 8,2 vào thế kỷ 18 và khoảng 8,1 ngày nay, vì nước hấp thụ khí cacbon điôxit từ không khí. $[\mathrm{H}^+]$ đã tăng lên bao nhiêu lần?

Theo @prop:lsc-ph-step, thừa số là $10^{0.1} \approx 1.26$. Nồng độ ion hiđrô đã tăng khoảng 26 %, dù độ pH chỉ đổi 0,1. Một thay đổi nhỏ trên một thang lôgarit có thể là một thay đổi lớn của đại lượng.
:::

## Nước và pOH

Nước cũng chứa các ion hiđroxit $\mathrm{OH}^-$, và ở 25 °C hai nồng độ thỏa mãn
$$ [\mathrm{H}^+] \cdot [\mathrm{OH}^-] = 10^{-14}. $$
Các nhà hóa học định nghĩa $\mathrm{pOH} = -\log [\mathrm{OH}^-]$ theo cùng cách. Quy tắc tích cho $\log[\mathrm{H}^+] + \log[\mathrm{OH}^-] = \log 10^{-14} = -14$, nên
$$ \mathrm{pH} + \mathrm{pOH} = 14. $$
Trong nước tinh khiết hai nồng độ bằng nhau, cả hai đều là $10^{-7}$, nên $\mathrm{pH} = 7$. Trong nước tẩy, với $\mathrm{pH} = 12.5$, pOH là 1,5.

## Pha loãng một axit

Axit clohiđric 0,1 mol/L cho khoảng 0,1 mol/L ion hiđrô, nên độ pH của nó là 1. Thêm nước cho đến khi thể tích lớn gấp 10 lần. Nồng độ giảm đi 10 lần, và độ pH tăng thêm 1, thành 2. Mỗi lần pha loãng 10 lần cộng thêm 1 vào độ pH.

Ta có thể làm cho axit có tính bazơ bằng cách pha loãng nó nhiều lần không? Không. Bản thân nước cho $10^{-7}$ mol/L ion hiđrô. Khi axit cho ít hơn thế nhiều, nước quyết định độ pH, và độ pH vẫn dưới 7. Tính cả các ion của nước, một phép tính cẩn thận cho
$$ [\mathrm{H}^+] = \frac{c}{2} + \sqrt{\frac{c^2}{4} + 10^{-14}} $$
với một axit có nồng độ $c$ mol/L. @fig:lsc-ph-dilute cho thấy kết quả: độ pH tăng theo các bước 1 cho đến khoảng 6, rồi nó uốn cong về phía 7.

::: figure fig:lsc-ph-dilute {fig=s18-lsc-ph-dilute width=0.85}
Độ pH của axit clohiđric 0,1 mol/L sau $k$ lần pha loãng 10 lần. Đường chấm chấm là $1 + k$. Các điểm đi theo nó cho đến $k = 5$ rồi nằm dưới đường nét đứt $\mathrm{pH} = 7$.
:::

::: pitfall pit:lsc-ph-mean
Một học sinh trộn 1 lít chất lỏng có pH 2 với 1 lít chất lỏng có pH 4, cả hai đều là axit, và nói rằng hỗn hợp có pH 3. Nhưng các ion cộng lại, không phải các độ pH. 2 lít chứa $0.01 + 0.0001 = 0.0101$ mol ion hiđrô, nên $[\mathrm{H}^+] \approx 0.00505$ mol/L và $\mathrm{pH} \approx 2.3$. Axit mạnh hơn quyết định gần như tất cả, như nguồn âm to hơn đã quyết định trong @sec:lsc-decibels.
:::

::: check chk:lsc-ph
1. Tìm độ pH khi $[\mathrm{H}^+] = 10^{-4}$ và khi $[\mathrm{H}^+] = 3 \cdot 10^{-9}$ mol/L.
2. Tìm $[\mathrm{H}^+]$ ứng với độ pH 6,5.
3. Giấm có pH 2,4 và sữa có pH 6,6. So sánh nồng độ ion hiđrô của chúng.
4. Một chất tẩy rửa có pOH 3. Độ pH của nó là bao nhiêu? Nó có tính axit hay bazơ?
:::
