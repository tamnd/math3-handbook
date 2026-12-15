---
title: "Nhanh đến đâu? Vận tốc, quãng đường và thời gian"
source: content/S9-ratio-and-rate/04-speed/index.md
source_hash: "bd7fb630"
translator: agent
reviewed_by: ""
---

Mai và Leo học cùng một trường. Mai đi bộ 1.2 km đến trường, và quãng đường đó mất 15 phút. Leo sống xa hơn và đạp xe 3 km trong 12 phút. @fig:spd-opening cho thấy mỗi bạn ở đâu sau mỗi 3 phút. Ai nhanh hơn? Leo đi xa hơn và mất ít thời gian hơn, nên Leo phải nhanh hơn. Nhưng Leo nhanh hơn bao nhiêu? Và ai nhanh hơn nếu Leo đi 3 km trong 20 phút, hay trong 40 phút?

::: figure fig:spd-opening {fig=s9-spd-opening width=1}
Mai đi bộ và Leo đạp xe đến trường. Mỗi chấm cho thấy bạn ấy ở đâu sau 3, 6, 9 phút và tiếp nữa, theo cùng một tỉ lệ quãng đường. Trong mỗi 3 phút Mai đi được 0.24 km và Leo đi được 0.75 km.
:::

Hãy nhìn các khoảng cách giữa các chấm trong @fig:spd-opening. Mọi khoảng cách của Mai đều là 0.24 km, và mọi khoảng cách của Leo đều là 0.75 km. Một khoảng cách là quãng đường đi trong 3 phút, nên trong mỗi 3 phút Leo đi xa hơn ba lần quãng đường của Mai. Quãng đường đi trong một đơn vị thời gian là con số cho bạn biết một người đi nhanh đến đâu. Trong chương này bạn học cách gọi tên con số này, vận tốc, và cách dùng nó để tìm một quãng đường hay một thời gian. Bạn cũng học một vận tốc có nghĩa gì khi vận tốc thay đổi trên đường đi, và cách vẽ một chuyến đi thành một đồ thị.

::: note {for=teachers}
Chương này coi vận tốc là một tỉ suất đơn vị của Chương 3: một quãng đường cho mỗi đơn vị thời gian, với một vận tốc đều. Một chuyến đi với vận tốc đều là một nhóm (một giờ và số ki-lô-mét của nó) lặp lại, như ở Chương 1. Vậy ba sự thật nối quãng đường, vận tốc và thời gian được chứng minh, và hình tam giác chỉ là một cách giúp nhớ. Các lỗi hay gặp rất khó bỏ. Học sinh viết 1 giờ 30 phút thành 1.30 giờ. Các em nhân ở chỗ phải chia khi đổi km/h sang m/s. Các em tìm vận tốc của một chuyến đi và về bằng trung bình cộng của hai vận tốc. Và các em đọc một đồ thị quãng đường theo thời gian như một bức tranh con đường, nên một đường đi lên là một con dốc. Mỗi lỗi có một ô “Lỗi hay gặp” trong bài. Hãy yêu cầu học sinh nói mỗi đáp số kèm đơn vị và kiểm tra nó bằng lẽ thường. Wu [@wu2016] giải thích vì sao một tỉ suất cần một vận tốc đều thì mới có nghĩa. Van de Walle, Karp và Bay-Williams [@vandewalle2019] đưa ra các hoạt động với đồ thị của các chuyến đi.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói vận tốc đều là gì, và tìm một vận tốc là quãng đường đi trong một đơn vị thời gian;
- tìm một quãng đường, một thời gian hay một vận tốc từ hai đại lượng kia, và nói vì sao mỗi sự thật là đúng;
- viết một thời gian tính bằng giờ và phút dưới dạng số thập phân hay phân số của giờ;
- đổi một vận tốc giữa km/h, m/s và m/phút;
- tìm vận tốc trung bình của một chuyến đi có các chặng với vận tốc khác nhau, và nói vì sao nói chung nó không phải là trung bình cộng của các vận tốc;
- vẽ và đọc một đồ thị quãng đường theo thời gian, tìm một vận tốc từ đồ thị, và tìm chỗ hai người gặp nhau.

## Trước khi bắt đầu

Bạn cần [[ratio]] và ý tưởng về một nhóm lặp lại (Chương 1), và các tỉ suất cho mỗi đơn vị, như giá tiền cho mỗi ki-lô-gam (Chương 3). Bạn cần nhân và chia số thập phân (S6, Chương 5 và 6). Bạn cần viết số phút thành phần của giờ, như 45 phút là $\tfrac{3}{4}$ giờ (S2, Chương 11, và S6, Chương 1). Bạn cũng cần biểu diễn các điểm trên hai trục và vẽ một đường thẳng đi qua chúng (S8, Chương 5 và 6).
