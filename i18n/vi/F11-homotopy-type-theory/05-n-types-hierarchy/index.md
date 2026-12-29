---
title: "Mệnh đề, tập hợp và thứ bậc các n-kiểu"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/index.md
source_hash: "fdd0f328"
translator: agent
reviewed_by: ""
---

Một số kiểu có nhiều nhất một phần tử, sai khác các đường. Một số kiểu có nhiều nhất một đường giữa hai phần tử, và một số kiểu có nhiều cấu trúc hơn. Chương này xếp loại các kiểu theo độ cao mà từ đó các đường của chúng không còn mang thông tin. Một kiểu co rút được ở bậc $-2$, một mệnh đề ở bậc $-1$, một tập hợp ở bậc $0$, và mỗi bậc tiếp theo cho phép các đường mang thông tin ở thêm một độ cao. Ta chứng minh rằng mỗi bậc đóng dưới việc lấy cái co rút, dưới kiểu $\Sigma$ và kiểu $\Pi$, và rằng một kiểu có đẳng thức quyết định được là một tập hợp, theo định lý Hedberg. Ta cũng chứng minh rằng các kiểu ở một bậc cố định tạo thành một kiểu ở bậc tiếp theo. Sau đó ta tìm bậc từ các không gian vòng, và ta chỉ ra rằng tính đơn trị không cho phép chọn một phần tử của $A$ từ $\neg\neg A$ cho mọi kiểu $A$. @fig:ntyp-ladder vẽ những nấc đầu tiên của chiếc thang này.

::: figure fig:ntyp-ladder {fig=f11-ntyp-ladder width=0.8}
Các bậc $-2$, $-1$, $0$ và $1$, mỗi bậc một ví dụ. Ở bậc $-2$, kiểu $\mathbf{1}$ có một điểm. Ở bậc $-1$, kiểu $\mathbf{0}$ không có điểm nào. Ở bậc $0$, kiểu $\mathbb{N}$ có nhiều điểm và có nhiều nhất một đường giữa hai điểm của nó. Ở bậc $1$, kiểu các tập hợp $\mathcal{U}_0^{\leq 0}$ có điểm $\mathbf{2}$ với hai vòng, $\mathrm{refl}$ và $\mathrm{ua}(\mathrm{exch})$, và có nhiều nhất một đường giữa hai vòng. Mỗi bước đi lên cho phép các đường mang thông tin ở thêm một độ cao.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được $n$-kiểu là gì với mỗi $n \ge -2$, và đổi qua lại giữa các bậc này và các mức h của F7;
- chứng minh rằng một kiểu là một mệnh đề, một tập hợp hoặc một $n$-kiểu, nhờ các quy tắc đóng cho cái co rút, kiểu $\Sigma$ và kiểu $\Pi$;
- chứng minh theo hai cách rằng một kiểu có đẳng thức quyết định được là một tập hợp, và nói rõ cách nào dùng tính ngoại diên của hàm;
- phân biệt một phép nhúng với một ánh xạ đơn ánh, và đưa ra một ánh xạ đơn ánh trên các điểm mà không phải là một phép nhúng;
- tìm bậc của một kiểu từ các không gian vòng của nó, và tìm bậc của kiểu của các $n$-kiểu;
- giải thích vì sao tính đơn trị bác bỏ việc chọn một phần tử từ một phủ định kép cho mọi kiểu, và phát biểu luật bài trung cho mệnh đề và phép hạ bậc vũ trụ cho mệnh đề dưới dạng các giả thiết được nêu tên.

## Kiến thức cần có

Bạn cần toàn bộ Chương 4. Nói riêng, bạn cần tính ngoại diên của hàm (@thm:uafe-weak-funext, @thm:uafe-funext) và việc là một tương đương là một tính chất (@thm:uafe-equivalence-property). Bạn cũng cần phép vận chuyển dọc theo $\mathrm{ua}$ (@lem:uafe-transport-ua) và hai vòng của $\mathcal{U}_0$ tại $\mathbf{2}$ (@prop:uafe-universe-not-set, @ex:uafe-two-matchings). Từ Chương 3, bạn cần các kiểu co rút được và các cái co rút (@prop:eqvt-retract-contractible, @prop:eqvt-sigma-contractible) cùng các thớ (@def:eqvt-fibre, @prop:eqvt-fibre-projection). Bạn cũng cần ba loại dữ liệu của một tương đương (@thm:eqvt-contractible-fibres) và định lý cơ bản (@thm:eqvt-fundamental-identity). Từ Chương 2, bạn cần các đường trong kiểu $\Sigma$ (@thm:pths-sigma-paths), phép vận chuyển trong các họ kiểu đường (@thm:pths-transport-paths) và các [[loop-space-of-type|không gian vòng]] (@def:pths-loops). Từ F7, bạn cần các [[contractible-type|kiểu co rút được]], các mệnh đề và các tập hợp (@def:idty-contractible), và tiên đề K cùng với UIP (@def:idty-uip, @thm:idty-k-uip). Với bài tập Lean, bạn cần tính không phân biệt chứng minh của Lean trong F7 (@prop:idty-lean-uip).
