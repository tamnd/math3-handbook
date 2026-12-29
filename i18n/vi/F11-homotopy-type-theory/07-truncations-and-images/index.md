---
title: "Phép chặt cụt và phân tích qua ảnh"
source: content/F11-homotopy-type-theory/07-truncations-and-images/index.md
source_hash: "502c3be8"
translator: agent
reviewed_by: ""
---

Một chứng minh của “có một $x$ với $P(x)$” có thể nêu tên một $x$, hoặc chỉ nói rằng một $x$ nào đó tồn tại. Lý thuyết kiểu cần cả hai cách hiểu. Chương này thêm phép $n$-chặt cụt $\lVert A \rVert_n$, một kiểu giữ lại các đường của $A$ tới độ cao $n$ và quên phần còn lại. Ở bậc $-1$, nó cho logic với sự tồn tại thuần túy, và ở bậc $0$, nó cho các thương tập hợp. Ta tính các kiểu đường của một phép chặt cụt, và định nghĩa các kiểu liên thông và các ánh xạ liên thông. Nhờ chúng, mỗi ánh xạ được phân tích theo đúng một cách thành một ánh xạ $n$-liên thông và một ánh xạ $n$-chặt cụt. Ở cuối chương, ta chứng minh rằng phép nối của các kiểu liên thông thì liên thông tới một bậc cao hơn, và rằng mặt cầu $S^n$ là $(n-1)$-liên thông. @fig:trnc-levels vẽ một kiểu ở ba bậc chặt cụt.

::: figure fig:trnc-levels {fig=f11-trnc-levels width=0.9}
Các phép chặt cụt của $X := S^1 + S^2$. Ở bên trái là $X$, gồm một đường tròn và một quả bóng rỗng. Tiếp theo là $\lVert X \rVert_1$, trong đó cái lỗ của đường tròn vẫn còn và quả bóng được lấp đầy, rồi $\lVert X \rVert_0$ với hai điểm, và $\lVert X \rVert_{-1}$ với một điểm.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu các quy tắc của phép $n$-chặt cụt, kèm vũ trụ và quy tắc tính của nó, và suy ra tính chất phổ dụng của nó;
- đọc “tồn tại thuần túy”, “hoặc theo nghĩa tồn tại thuần túy” và tiên đề chọn cho các tập hợp dưới dạng các kiểu, và chứng minh rằng tính đơn trị bác bỏ một phép chọn từ $\lVert A \rVert$ cho mọi kiểu $A$;
- tính các kiểu đường của $\lVert A \rVert_n$ và các không gian vòng của một phép chặt cụt nhờ mã hóa và giải mã;
- chứng minh rằng một kiểu hay một ánh xạ là $n$-liên thông nhờ nguyên lý quy nạp cho các ánh xạ liên thông;
- phân tích một ánh xạ qua $n$-ảnh của nó, và chứng minh rằng kiểu của các phân tích như thế là co rút được;
- dựng thương tập hợp của một kiểu theo một quan hệ, và chứng minh rằng các kiểu đường của nó chính là quan hệ đó khi quan hệ là một quan hệ tương đương;
- đưa ra cận cho tính liên thông của các phép nối, các phép treo và các mặt cầu.

## Kiến thức cần có

Bạn cần toàn bộ Chương 5: các mệnh đề và các tập hợp (@prop:ntyp-prop-characterization, @lem:ntyp-logical-equivalence), [[propositional-extensionality|tính ngoại diên của mệnh đề]] (@prop:ntyp-prop-extensionality), các quy tắc đóng (@thm:ntyp-closure), các ánh xạ chặt cụt (@def:ntyp-truncated-map, @prop:ntyp-truncated-maps) và kiểu của các $n$-kiểu (@thm:ntyp-type-of-types). Từ Chương 4, bạn cần [[function-extensionality|tính ngoại diên của hàm]] (@thm:uafe-funext), các ánh xạ đi ra từ các phép tạo kiểu (@prop:uafe-choice, @cor:uafe-universal-dependent) và sự tương ứng giữa các họ và các ánh xạ (@thm:uafe-families-maps). Từ Chương 3, bạn cần các thớ (@def:eqvt-fibre, @prop:eqvt-fibre-projection) và ba loại dữ liệu cho một tương đương (@thm:eqvt-contractible-fibres). Từ Chương 6, bạn cần đường tròn, bộ đối cân bằng và phép nối (@def:hits-circle, @def:hits-coequalizer, @def:hits-join-wedge-cofiber) cùng các ánh xạ đi ra từ chúng. Từ F4, bạn cần các kiểu thương của Lean (@def:sfq-quotient-type) để so sánh, và từ F7, bạn cần định lý Diaconescu (@thm:lkern-diaconescu).
