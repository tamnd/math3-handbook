---
title: Nhanh đến đâu?
source: content/S9-ratio-and-rate/04-speed/01-how-fast.md
source_hash: "0f8cdf33"
translator: agent
reviewed_by: ""
---

Hai vận động viên tập chạy trên một đường chạy. Mai chạy 800 m trong 4 phút. Leo chạy 1500 m trong 6 phút. Ai chạy nhanh hơn? Câu hỏi này khó hơn câu hỏi của @fig:spd-opening. Leo đi xa hơn, nhưng Leo cũng mất nhiều thời gian hơn. Các quãng đường không so sánh được, vì các thời gian khác nhau, và các thời gian không so sánh được, vì các quãng đường khác nhau.

Cách giải quyết là so sánh hai vận động viên trong cùng một thời gian. Hãy lấy một phút. Nếu Mai chạy đều, bạn ấy chạy $800 \div 4 = 200$ m trong mỗi phút. Leo chạy $1500 \div 6 = 250$ m trong mỗi phút. Bây giờ các thời gian như nhau, một phút, và trong một phút Leo đi xa hơn. Vậy Leo nhanh hơn.

## Vận tốc là một tỉ suất đơn vị

Mai và Leo chạy đều: phút nào cũng giống mọi phút khác. @fig:spd-steady cho thấy một ô tô đi 60 km trong mỗi giờ, dưới dạng một trục số kép. Mỗi cặp số, số này đặt trên số kia, thuộc về một thời điểm của chuyến đi.

::: figure fig:spd-steady {fig=s9-spd-steady width=1}
Một ô tô với vận tốc đều 60 km/h. Sau 1, 2 và 3 giờ ô tô đã đi được 60, 120 và 180 km. Mọi cặp số đều theo tỉ số $1 : 60$. Cặp số của một giờ được đánh dấu.
:::

Các thời gian và các quãng đường trong @fig:spd-steady theo tỉ số $1 : 60$. Mỗi giờ là một nhóm gồm 1 giờ và 60 km lặp lại, như ở Chương 1. Đây là điều ta muốn nói khi nói về một vận tốc đều.

::: definition def:spd-speed (Vận tốc) {lean="none: school language for motion at a constant rate; the hidden layer states the facts about the numbers"}
Một vật chuyển động với **vận tốc đều** khi thời gian và quãng đường giữ cùng một tỉ số trên mọi phần của chuyến đi: trong những thời gian bằng nhau nó đi những quãng đường bằng nhau. Khi đó **vận tốc** của nó là quãng đường mà nó đi được trong một đơn vị thời gian.
:::

Vậy một vận tốc là một [[unit-rate]], như ở Chương 3: một [[rate]] của quãng đường với thời gian, cho một đơn vị thời gian. Ta viết một vận tốc bằng đơn vị quãng đường, một dấu gạch chéo và đơn vị thời gian. Ô tô đi 60 km trong mỗi giờ, nên vận tốc của nó là 60 km/h, đọc là “60 ki-lô-mét trên giờ”. Chữ “trên” nghĩa là “trong mỗi” hay “cho mỗi”. Mai chạy 200 m trong mỗi phút, nên vận tốc của bạn ấy là 200 m/phút, đọc là “200 mét trên phút”.

::: example ex:spd-speeds (Các vận tốc đều)
- Trong @fig:spd-opening Mai đi bộ 0.24 km trong mỗi 3 phút. Trong 15 phút bạn ấy đi 5 chặng như thế và đi được 1.2 km. Trong một phút bạn ấy đi được $1.2 \div 15 = 0.08$ km, tức là 80 m. Vận tốc của bạn ấy là 80 m/phút.
- Leo đạp xe 3 km trong 12 phút. Trong một phút bạn ấy đi được $3 \div 12 = 0.25$ km, tức là 250 m. Vận tốc của bạn ấy là 250 m/phút.
- Âm thanh truyền trong không khí khoảng 340 m trong mỗi giây. Vận tốc của nó khoảng 340 m/s, đọc là “mét trên giây”.
:::

Hầu hết các chuyến đi thật không đều. Một xe buýt chạy chậm lại ở các góc đường và dừng để đón khách. @fig:spd-not-steady cho thấy một ô tô và một xe buýt trong cùng năm phút.

::: figure fig:spd-not-steady {fig=s9-spd-not-steady width=1}
Vị trí của một ô tô và một xe buýt sau mỗi phút, theo cùng một tỉ lệ. Các khoảng cách của ô tô bằng nhau: nó đi 1 km trong mỗi phút. Các khoảng cách của xe buýt không bằng nhau, và trong phút thứ hai nó không di chuyển.
:::

::: example ex:spd-bus (Một chuyến đi không đều)
Trong năm phút của @fig:spd-not-steady xe buýt đi được 0.5, 0, 0.8, 0.3 và 0.8 km. Những thời gian bằng nhau cho những quãng đường khác nhau, nên xe buýt không chuyển động với vận tốc đều. Với xe buýt, “quãng đường trong một phút” không có một đáp số duy nhất. Ở @sec:average-speed bạn sẽ thấy nên cho vận tốc nào với một chuyến đi như thế này.
:::

## Nhanh hơn nghĩa là xa hơn và sớm hơn

Ta nói Leo nhanh hơn Mai khi vận tốc của Leo lớn hơn: trong mỗi đơn vị thời gian Leo đi xa hơn. Mệnh đề sau cho thấy điều này khớp với hai cách mà mọi người so sánh trong đời sống.

::: proposition prop:spd-faster (Nhanh hơn nghĩa là xa hơn và sớm hơn)
Mai và Leo chuyển động với vận tốc đều, và vận tốc của Leo lớn hơn vận tốc của Mai. Khi đó trong một thời gian bất kỳ Leo đi xa hơn Mai. Và với một quãng đường bất kỳ Leo cần ít thời gian hơn Mai.
:::

::: proof
Lấy phút làm đơn vị thời gian. Trong một số tự nhiên phút, như 7 phút, mỗi bạn đi 7 nhóm quãng đường một phút của mình (@prop:rat-groups). Bảy nhóm của một số lớn hơn thì nhiều hơn bảy nhóm của một số nhỏ hơn, nên Leo đi xa hơn. Với một phần của phút, lý do cũng vậy. Với vận tốc đều, một phần ba phút cho một phần ba quãng đường của một phút, và một phần ba của quãng đường lớn hơn thì lớn hơn. Vậy trong một thời gian bất kỳ Leo đi xa hơn.

Bây giờ cho cả hai bạn đi cùng một quãng đường, như từ cổng đến trường. Hãy nhìn vào thời điểm Mai đến trường. Đến lúc đó Leo đã đi xa hơn Mai, nên Leo đã qua trường rồi. Vậy Leo đến nơi trước: Leo cần ít thời gian hơn.
:::

## Tìm một vận tốc

Để tìm một vận tốc, hãy tìm quãng đường đi trong một đơn vị thời gian. Dùng cùng một đơn vị thời gian cho cả hai vật chuyển động, và cùng một đơn vị quãng đường, nếu không các số sẽ không so sánh được.

::: example ex:spd-compare (Ai nhanh hơn?)
Một đoàn tàu đi 270 km trong 3 giờ với vận tốc đều. Một xe khách đi 340 km trong 4 giờ với vận tốc đều. Xe nào nhanh hơn?

Bước 1. Viết quãng đường và thời gian của mỗi xe. Đoàn tàu đi 270 km trong 3 h. Xe khách đi 340 km trong 4 h.

Bước 2. Chia quãng đường cho số đơn vị thời gian. Đoàn tàu đi $270 \div 3 = 90$ km trong mỗi giờ. Xe khách đi $340 \div 4 = 85$ km trong mỗi giờ.

Bước 3. So sánh các vận tốc, kèm đơn vị. Đoàn tàu đi với vận tốc 90 km/h và xe khách đi với vận tốc 85 km/h, nên đoàn tàu nhanh hơn. Kiểm tra: trong 3 giờ xe khách đi $3 \times 85 = 255$ km, ít hơn 270 km của đoàn tàu.
:::

::: pitfall pit:spd-farther (Quãng đường dài hơn không phải là vận tốc lớn hơn)
Bố của Mai lái xe 20 km đi làm. Leo đạp xe 3 km đến trường. Leo nói: “Vậy ô tô nhanh hơn.” Các quãng đường không chứng minh được điều đó: nếu chuyến xe mất 2 giờ vì tắc đường, ô tô đi với vận tốc 10 km/h. Tương tự, một thời gian ngắn hơn tự nó không chứng minh được một vận tốc lớn hơn. Một vận tốc cần cả hai số, quãng đường và thời gian.
:::

::: check chk:spd-how-fast
1. Một người đi xe đạp đi 45 km trong 3 giờ với vận tốc đều. Tìm vận tốc theo km/h.
2. Một con rùa bò 12 m trong 4 phút một cách đều đặn. Tìm vận tốc của nó theo m/phút.
3. Vận động viên A chạy 400 m trong 2 phút. Vận động viên B chạy 1000 m trong 4 phút. Cả hai chạy đều. Ai nhanh hơn?
4. Một thang máy đi lên 3 tầng, dừng 30 giây, rồi đi lên 5 tầng. Nó có chuyển động với vận tốc đều không? Hãy nói vì sao.
:::
