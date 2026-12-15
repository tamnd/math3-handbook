---
title: Những biểu đồ đánh lừa mắt
source: content/S8-patterns-rules-and-data/09-which-graph/04-wgr-tricks.md
source_hash: "a25ffcdc"
translator: agent
reviewed_by: ""
---

Một biểu đồ có thể nói thật bằng các con số mà vẫn đánh lừa mắt. Kim, Ben và Mai muốn làm lớp trưởng. Kim được 48 phiếu, Ben được 50 phiếu và Mai được 52 phiếu. Mai vẽ hai biểu đồ cột ở @fig:wgr-cut.

::: figure fig:wgr-cut {fig=s8-wgr-cut width=1}
Cùng các số phiếu 48, 50 và 52, trong hai biểu đồ cột. (a) Thang đo bắt đầu từ 0. (b) Thang đo bắt đầu từ 46, nên cột của Mai trông cao gấp 3 lần cột của Kim.
:::

Ở biểu đồ (b), cột của Kim cao 2 bước và cột của Mai cao 6 bước. Cột của Mai trông cao gấp 3 lần cột của Kim, như thể bạn ấy thắng rất xa. Nhưng 52 phiếu chỉ nhiều hơn 48 phiếu là 4. Biểu đồ (a) kể câu chuyện thật: ba kết quả rất gần nhau.

::: proposition prop:wgr-zero (Các cột so sánh từ 0)
Trong một biểu đồ cột có thang đo bắt đầu từ 0 và có các bước bằng nhau, một cột dài gấp đôi thì biểu diễn một số lượng gấp đôi.
:::

::: proof (Vì sao lại như vậy)
Với các bước bằng nhau tính từ 0, mỗi đơn vị của số lượng thêm cùng một độ dài vào cột. Vậy độ dài của một cột bằng số lượng nhân với độ dài của một đơn vị. Số lượng gấp đôi cho độ dài gấp đôi. Khi thang đo bắt đầu từ 46, 46 đơn vị đầu tiên bị cắt khỏi mọi cột, và các độ dài không còn theo đúng các số lượng nữa.
:::

Biểu đồ đoạn thẳng thì khác. Bạn đọc một biểu đồ đoạn thẳng để thấy nó lên và xuống, nên thang đo của nó có thể bắt đầu gần các số đo, như bạn đã thấy ở @sec:lgraph-scale. Đường gấp khúc ở chân thang đo cho người đọc biết rằng một phần đã bị cắt bỏ. Trong một biểu đồ cột, người đọc so sánh các độ dài, nên hãy bắt đầu thang đo từ 0.

Mẹo thứ hai dùng hình vẽ. Lớp của Ben thu gom được 10 kg giấy, và lớp của Mai thu gom được 20 kg. Ở @fig:wgr-picture (a), cái hộp của Mai cao gấp đôi cái hộp của Ben, và cũng rộng gấp đôi.

::: figure fig:wgr-picture {fig=s8-wgr-picture width=1}
Lớp của Ben thu gom được 10 kg giấy, và lớp của Mai thu gom được 20 kg. (a) Cái hộp của Mai cao gấp đôi và rộng gấp đôi, nên nó trông lớn gấp 4 lần. (b) Một biểu đồ tranh công bằng: mỗi hộp là 10 kg.
:::

Diện tích của một hình chữ nhật bằng chiều dài nhân với chiều rộng (@sec:arect-length-times-width). Cao gấp đôi và rộng gấp đôi làm cho diện tích lớn gấp $2 \times 2 = 4$ lần. Vậy mắt nhìn thấy lượng giấy gấp 4 lần, chứ không phải gấp đôi. Biểu đồ (b) thì công bằng: mỗi hộp là 10 kg, và Mai có 2 hộp.

::: pitfall pit:wgr-steps (Một thang đo có các bước không bằng nhau)
Hãy nhìn các số trên thang đo trước khi nhìn các cột. Trên một số biểu đồ, các số là 0, 5, 10, 50, 100 với khoảng cách giữa chúng như nhau. Khi đó các cột không theo đúng các số lượng. Bạn gặp mẹo này trong trò chơi ở @sec:wgr-story.
:::

::: check chk:wgr-tricks
1. Một biểu đồ cột về số hàng bán được của hai cửa hàng có thang đo bắt đầu từ 90. Cửa hàng A bán được 95 đồ chơi và cửa hàng B bán được 100. Cột của B trông cao gấp mấy lần? B bán được nhiều hơn bao nhiêu đồ chơi?
2. Một tấm áp phích vẽ một đồng xu cho 1 bạn và một đồng xu rộng gấp 3 lần và cao gấp 3 lần cho 3 bạn. Đồng xu lớn trông lớn gấp mấy lần?
3. Vì sao một biểu đồ đoạn thẳng về nhiệt độ có thể bắt đầu thang đo từ 30?
:::
