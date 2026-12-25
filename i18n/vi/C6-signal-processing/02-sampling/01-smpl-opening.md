---
title: "Âm nghe sai"
source: content/C6-signal-processing/02-sampling/01-smpl-opening.md
source_hash: "cf895033"
translator: agent
reviewed_by: ""
---

Một chương trình phát một âm thuần 7000 Hz, và một máy ghi âm rẻ tiền ghi lại 8000 số mỗi giây. Khi phát lại các số đó, bạn nghe thấy 1000 Hz. Máy ghi không hỏng. Các số của nó cũng đúng với âm 1000 Hz.

Bạn có thể kiểm tra điều này bằng tay. Một mẫu của âm là $\cos(2\pi \cdot 7000 \cdot \frac{n}{8000})$ với một số nguyên $n$. Vì $7000 = 8000 - 1000$ nên góc bằng $2\pi n - 2\pi \cdot 1000 \cdot \frac{n}{8000}$. Côsin không nhận ra $2\pi n$, và cũng không nhận ra dấu. Vậy mẫu bằng $\cos(2\pi \cdot 1000 \cdot \frac{n}{8000})$ với mọi $n$.

## Sự gập tần số

Trong chương này, $F > 0$ là tốc độ lấy mẫu, tức số mẫu ta lấy trong mỗi giây. Các mẫu của một hàm $f$ theo thời gian $t$ là các số $x[n] = f(\frac nF)$ với $n \in \mathbb{Z}$.

::: proposition prop:smpl-folding (Sự gập của một âm) {lean="none: thư viện này chỉ có phần 1 trong bốn phần, chưa có tần số mà một âm bị gập về"}
Cho $F > 0$ và cho $\nu$ là một số thực. Đặt $r = \nu - F \lfloor \nu/F \rfloor$, nên $0 \le r < F$. Cho $\nu_0 = r$ và $s = 1$ nếu $r \le \frac F2$, và cho $\nu_0 = F - r$ và $s = -1$ nếu $r > \frac F2$.

1. Với mọi số nguyên $j$ và $n$, $\cos(2\pi \nu \frac nF) = \cos(2\pi |\nu - jF| \frac nF)$.
2. Có đúng một số trong $[0, \frac F2]$ có dạng $|\nu - jF|$ với $j$ nguyên. Đó là $\nu_0$.
3. Với mọi số nguyên $n$, $\sin(2\pi \nu \frac nF) = s \sin(2\pi \nu_0 \frac nF)$. Nếu $\nu_0$ là $0$ hoặc $\frac F2$ thì tất cả các số này bằng $0$.
4. Hai tần số khác nhau trong $[0, \frac F2]$ có các côsin với những mẫu khác nhau.
:::

Phần 1 chính là phép tính ở trên. Với phần 2, các điểm $jF$ chia đường thẳng thành các đoạn, và mỗi số cách điểm gần nó nhất một khoảng không quá $\frac F2$. @exr:smpl-folding yêu cầu viết ra các chi tiết. Với $\nu = \frac F2$, cả $j = 0$ và $j = 1$ đều cho giá trị $\frac F2$, nhưng giá trị đó vẫn là duy nhất.

Tần số $\frac F2$ là **tần số gấp** của tốc độ $F$. Tên gọi này đến từ đồ thị trong @fig:smpl-folding. Hãy đánh dấu các tần số trên một dải giấy, rồi gấp dải giấy tại mỗi bội của $\frac F2$. Khi đó mọi tần số có cùng các mẫu nằm chồng lên nhau.

::: algorithm alg:smpl-fold (Tần số sau khi gập)
1. đầu vào: một tần số $\nu$ và một tốc độ $F > 0$.
2. Tính phần dư $r = \nu - F\lfloor \nu/F \rfloor$.
3. Nếu $r > \frac F2$, trả về tần số $F - r$ và dấu $-1$.
4. đầu ra: trong trường hợp còn lại, tần số $r$ và dấu $1$.
:::

```go file=examples/C6/sampling/fold.go region=fold
r := nu - F*math.Floor(nu/F) // 0 <= r < F
if r > F/2 {
    return F - r, -1
}
return r, 1
```

::: example ex:smpl-chord (Một hợp âm có một âm quá cao)
Một hợp âm có các tần số $2000$, $3000$ và $4500$ Hz, theo tỉ lệ $4 : 6 : 9$. Ta lấy mẫu nó ở $F = 8000$. Hai âm đầu nằm dưới $4000$ Hz và được giữ nguyên. Với âm thứ ba, $r = 4500 > 4000$, nên $\nu_0 = 8000 - 4500 = 3500$. Bạn nghe thấy $2000$, $3000$ và $3500$ Hz, theo tỉ lệ $4 : 6 : 7$. Nếu âm thứ ba là một sin thì nó còn đổi dấu.
:::

Hiện tượng này có tên là [[aliasing|chồng phổ]]: đằng sau cùng một danh sách mẫu có nhiều tần số, và mỗi tần số là một bí danh của các tần số kia.

::: pitfall pit:smpl-too-late
Không phép tính nào trên các mẫu gỡ được sự gập, vì danh sách của $7000$ Hz và danh sách của $1000$ Hz bằng nhau. Muốn chống chồng phổ bằng cách nào thì cũng phải làm trước khi lấy mẫu (@sec:smpl-space).
:::

## Một bánh xe trong phim

Một bộ phim ghi $24$ khung hình mỗi giây. Một bánh xe có một vạch trắng quay $23$ vòng mỗi giây. Giữa hai khung hình, vạch tiến lên $\frac{23}{24}$ vòng. Trên màn ảnh, điều đó trông giống hệt như vạch lùi lại $\frac{1}{24}$ vòng. Vì vậy bánh xe có vẻ quay ngược, mỗi giây một vòng.

Một vạch đang quay thì có chiều, còn một côsin thì không. Ta mô tả vạch bằng $e^{2\pi i \nu t}$, trong đó $\nu$ dương ứng với một chiều và $\nu$ âm ứng với chiều kia. Các mẫu của $e^{2\pi i \nu t}$ ở tốc độ $F$ cũng là các mẫu của $e^{2\pi i (\nu - jF)t}$ với mọi số nguyên $j$. Bây giờ có đúng một giá trị $\nu - jF$ nằm trong $(-\frac F2, \frac F2]$, và dấu của nó là chiều mà bạn nhìn thấy. Dấu $s$ trong @prop:smpl-folding là dấu vết của chiều này trong một sin.

::: check chk:smpl-opening
1. Những tần số nào từ $0$ đến $30$ kHz nghe như $1$ kHz khi tốc độ là $8$ kHz?
2. Một bộ phim có $24$ khung hình mỗi giây quay một bánh xe có một vạch, quay $49$ vòng mỗi giây. Bạn nhìn thấy gì?
:::
