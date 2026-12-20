---
title: Đồng luân và tương đương đồng luân
source: content/G5-algebraic-topology/01-homotopy/index.md
source_hash: "b6c090b4"
translator: agent
reviewed_by: ""
---

Một câu đùa cũ nói rằng nhà tôpô học không phân biệt được cái cốc cà phê với cái bánh vòng. Cái cốc là một khối đặc có một lỗ, lỗ của quai cầm. Hãy nặn nó bằng đất sét mềm, ấn lòng cốc xuống vào quai, và cái cốc trở thành một vòng đặc. @fig:htpy-opening cho thấy bốn giai đoạn. Câu đùa nói về phép đồng phôi, nhưng chương này hỏi một câu hỏi yếu hơn. Ta cho phép không gian bị ép lại và làm dày thêm, chứ không chỉ bị uốn cong, và khi đó nhiều không gian hơn trở nên giống nhau. Một vòng đặc co lại về đường tròn ở lõi của nó, và một đĩa co lại về tâm của nó. Hai không gian giống nhau sai khác loại biến dạng này thì có cùng kiểu đồng luân.

::: figure fig:htpy-opening {fig=g5-htpy-opening width=0.95}
Một cái cốc cà phê biến dạng thành một cái bánh vòng qua bốn giai đoạn, nhìn theo một lát cắt thẳng đứng. (a) Cái cốc, với lòng cốc và quai. (b) Lòng cốc thấp hơn và rộng hơn. (c) Lòng cốc giờ là một đĩa phẳng bên cạnh quai. (d) Đĩa đã đi vào quai, và khối đặc là một vòng. Mỗi giai đoạn đồng phôi với giai đoạn kế tiếp, và vòng co lại về đường tròn được vẽ ở lõi của nó.
:::

Câu hỏi của chương này là làm sao quyết định hai không gian có cùng kiểu đồng luân hay không, và làm sao thấy được rằng chúng không cùng kiểu. Mục 1.1 nêu câu hỏi cho các chữ cái in hoa và nhắc lại sáu không gian xuyên suốt cuốn sách. Các mục 1.2 đến 1.5 xây dựng công cụ: các lớp đồng luân của ánh xạ, các tương đương đồng luân, các phép co rút biến dạng, các trụ và các nón. Mục 1.6 biến việc co một không gian con co rút được thành một tương đương đồng luân, và nhờ đó một đồ thị trở thành một tổng nêm các đường tròn. Mục 1.7 xét các không gian hữu hạn, nơi một chương trình ngắn quyết định được câu hỏi.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các đồng luân và các phép co rút biến dạng bằng công thức, và kiểm tra tính liên tục của chúng trên các không gian thương;
- quyết định kiểu đồng luân của các chữ cái in hoa, mặt phẳng bị thủng, dải Möbius, xuyến bị thủng và một đồ thị hữu hạn;
- dùng các trụ ánh xạ, các nón và các phép treo, cùng tính chất mở rộng đồng luân;
- rút gọn một không gian $T_0$ hữu hạn về lõi của nó bằng tay và bằng gói Go `finitespace`, và quyết định hai không gian hữu hạn có cùng kiểu đồng luân hay không.

## Kiến thức cần có

Từ G1 bạn cần [[quotient-topology|các không gian thương]] và phép thử cho các ánh xạ đi ra từ một không gian thương (@thm:spq-quotient-universal, @prop:spq-closed-surjection), [[wedge-sum|các tổng nêm]] và [[adjunction-space|các không gian dán]] (@def:spq-wedge, @def:spq-adjunction), cùng đường tròn và các mặt cầu (@prop:spq-circle, @prop:tcpt-sphere). Bạn cũng cần các không gian [[top-compact-space|compact]], [[hausdorff-space|các không gian Hausdorff]] và bổ đề ống (@thm:tcpt-homeomorphism, @thm:tcpt-tube), các không gian liên thông đường, [[path-component|các thành phần liên thông đường]] và không gian cái lược (@def:tcon-path-connected, @def:tcon-path-component, @prop:tcon-comb), và [[homotopy|các đồng luân]] với luật mũ (@def:fsp-homotopy, @thm:fsp-exponential-law). Mục 1.7 dùng [[t0-space|các không gian $T_0$]] (@def:sax-t0) cùng [[partial-order|các thứ tự bộ phận]] và [[hasse-diagram|các biểu đồ Hasse]] của F1. Từ N3 bạn cần các đường đi (@def:mcon-path) và bổ đề số Lebesgue (@thm:cpt-lebesgue-number).
