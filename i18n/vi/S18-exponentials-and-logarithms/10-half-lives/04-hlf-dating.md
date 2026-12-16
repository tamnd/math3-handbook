---
title: Định tuổi bằng cacbon
source: content/S18-exponentials-and-logarithms/10-half-lives/04-hlf-dating.md
source_hash: "a3c64003"
translator: agent
reviewed_by: ""
---

Một mẩu than từ một bếp lửa cũ, một khúc xương hay một dụng cụ bằng gỗ: nó bao nhiêu tuổi? Nếu nó đến từ một sinh vật, chu kỳ bán rã của cacbon-14 có thể cho ta biết.

## Chiếc đồng hồ trong các sinh vật

Phần lớn các nguyên tử cacbon là cacbon-12, loại bền. Trên cao trong không khí, các tia từ vũ trụ tạo ra một số nhỏ nguyên tử cacbon-14, loại có tính phóng xạ. Cây cối hấp thụ cacbon từ không khí, động vật ăn cây, và vì thế mọi sinh vật có tỉ lệ cacbon-14 xấp xỉ bằng tỉ lệ trong không khí: khoảng một nguyên tử trong một triệu triệu. Khi cây hay con vật chết, nó không hấp thụ cacbon mới nữa. Từ đó cacbon-14 của nó phân rã, với chu kỳ bán rã khoảng 5730 năm [@godwin1962], còn cacbon-12 thì giữ nguyên (@fig:hlf-carbon-cycle).

::: figure fig:hlf-carbon-cycle {fig=s18-hlf-carbon-cycle width=0.85}
Các tia từ vũ trụ tạo ra cacbon-14 trong không khí. Cây cối hấp thụ nó, và động vật ăn cây, nên tỉ lệ cacbon-14 trong các sinh vật bằng tỉ lệ trong không khí. Sau khi chết sự hấp thụ dừng lại, và cacbon-14 phân rã với chu kỳ bán rã 5730 năm.
:::

Một phòng thí nghiệm đo tỉ lệ $f$ của cacbon-14 vẫn còn trong mẫu vật, so với vật chất sống. Với $H = 5730$ năm, tỉ lệ sau $t$ năm là $f = \left(\frac12\right)^{t/5730}$ theo @thm:hlf-half-life. Ta giải tìm $t$.

::: proposition prop:hlf-age (Tuổi từ tỉ lệ)
Cho một mẫu vật giữ lại tỉ lệ $f$ của cacbon-14 của nó, với $0 < f \le 1$. Khi đó tuổi của nó tính bằng năm là
$$ t = 5730 \cdot \log_2 \frac1f = 5730 \cdot \frac{\log \frac1f}{\log 2}. $$
:::

::: proof
Từ $f = \left(\frac12\right)^{t/5730}$, lấy nghịch đảo: $\frac1f = 2^{t/5730}$. Theo định nghĩa của lôgarit (@def:logd-log), $\frac{t}{5730} = \log_2 \frac1f$. Nhân với 5730, và đổi cơ số bằng @thm:logl-change.
:::

::: example ex:hlf-charcoal (Than từ một bếp lửa)
Than từ một bếp lửa trong một hang động có 30 % lượng cacbon-14 của gỗ sống. Nó bao nhiêu tuổi?

Ở đây $\frac1f = \frac{1}{0.3}$, và $t = 5730 \cdot \frac{\log 3.333}{\log 2} \approx 5730 \cdot 1.737 \approx 9950$ năm. Kiểm tra: $9950$ năm là $1.737$ chu kỳ bán rã, và $\left(\frac12\right)^{1.737} \approx 0.30$. Ngọn lửa đã cháy khoảng 10 000 năm trước.
:::

@fig:hlf-carbon-curve cho thấy đồ thị của $f$ theo tuổi.

::: figure fig:hlf-carbon-curve {fig=s18-hlf-carbon-curve width=0.7}
Tỉ lệ cacbon-14 còn lại sau $t$ năm. Các bước giảm một nửa ở 5730, 11 460, 17 190 và 22 920 năm. Các đường nét đứt đọc tuổi của mẩu than trong @ex:hlf-charcoal: chiều cao 0,30 ứng với tuổi 9950 năm.
:::

## Tuổi chính xác đến đâu?

Không có phép đo nào chính xác tuyệt đối. Giả sử phòng thí nghiệm tìm tỉ lệ $f$ với sai số 1 %. Sai số của tuổi lớn đến đâu? Câu trả lời không phụ thuộc vào tuổi.

::: proposition prop:hlf-error (Một sai số cố định tính theo phần trăm)
Nếu tỉ lệ đo được là $f(1 + e)$ thay vì $f$, với $e > -1$, thì tuổi mà @prop:hlf-age cho nhỏ hơn $5730 \log_2(1 + e)$ năm.
:::

::: proof
Theo quy tắc thương của lôgarit, $\log_2 \frac{1}{f(1 + e)} = \log_2 \frac1f - \log_2(1 + e)$. Nhân với 5730.
:::

Với $e = 0.01$, sai số là $5730 \cdot \frac{\log 1.01}{\log 2} \approx 82$ năm. Một mẫu vật 2000 năm tuổi và một mẫu vật 20 000 năm tuổi có cùng sai số khoảng 82 năm.

::: pitfall pit:hlf-dinosaurs (Phương pháp định tuổi bằng cacbon có giới hạn)
“Phương pháp định tuổi bằng cacbon cho thấy một khúc xương khủng long có tuổi 66 triệu năm.” Điều này sai. Sau 50 000 năm, tỉ lệ là $\left(\frac12\right)^{50\,000/5730} \approx 0.0024$, chưa đến một phần tư của một phần trăm. Sau 66 triệu năm, $\left(\frac12\right)^{11\,500}$ nhỏ đến mức không còn lấy một nguyên tử cacbon-14 nào. Phương pháp định tuổi bằng cacbon dùng được cho đến khoảng 50 000 năm.
:::

Với những vật cổ hơn, các nhà khoa học dùng các nguyên tử có chu kỳ bán rã dài hơn. Urani-238 có chu kỳ bán rã 4470 triệu năm, và kali-40 có 1250 triệu năm. Với chúng, các nhà địa chất tìm tuổi của đá; Trái Đất có tuổi khoảng 4500 triệu năm. @fig:hlf-isotopes cho thấy các chu kỳ bán rã trên một thang gồm các lũy thừa của 10.

::: figure fig:hlf-isotopes {fig=s18-hlf-isotopes width=1}
Chu kỳ bán rã của một số nguyên tử phóng xạ, trên một thang mà mỗi bước là một thừa số 10 của thời gian tính bằng giây. Chúng đi từ poloni-214 (164 phần triệu giây) đến urani-238 (4470 triệu năm).
:::

::: remark rem:hlf-calibration (Không khí không phải lúc nào cũng như nhau)
Phương pháp này giả sử rằng tỉ lệ cacbon-14 trong không khí không bao giờ thay đổi. Điều này không hoàn toàn đúng, nên các phòng thí nghiệm hiệu chỉnh các tuổi bằng những bảng lập từ vòng gỗ của các cây cổ thụ, gọi là đường cong hiệu chuẩn.
:::

::: check chk:hlf-dating
1. Một khúc xương có 25 % lượng cacbon-14 của xương trong cơ thể sống. Nó bao nhiêu tuổi? Hãy làm mà không dùng máy tính.
2. Một dụng cụ bằng gỗ có 80 % lượng cacbon-14 của gỗ sống. Nó bao nhiêu tuổi?
3. Sau 1000 năm còn lại tỉ lệ cacbon-14 bao nhiêu?
4. Hai phòng thí nghiệm đo tỉ lệ của cùng một mẫu vật: 0,60 và 0,62. Hai tuổi cách nhau bao xa?
:::
