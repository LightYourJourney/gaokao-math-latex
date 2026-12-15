# Blocked 卷台账（131 卷）

- 生成方式：由 `source-manifest.json` 中 `production_state = "blocked"` 的卷逐条导出，**只读派生**，不新增判断。
- 结论口径：每卷的当前结论统一为**「维持 blocked：不进入题库正文」**，并按 `blocked_from` 与 `resume_action` 记明原因和解除条件。
本台账是暂不交付的登记，不是永久裁定。内容修订待独立复核与来源无法裁决两种情况均保留为 blocked。

## 分类统计

| blocked_from | 卷数 |
| --- | --- |
| `compiled` | 2 |
| `complete` | 21 |
| `legacy_unverified` | 2 |
| `planned` | 105 |
| `transcription_draft` | 1 |

## 逐卷结论

| 年份 | 卷 | blocked_from | issue 数 | 当前结论与解除条件 |
| --- | --- | --- | --- | --- |
| 1977 | `gk-1977-regular-fujian-arts` | `planned` | 5 | 维持 blocked；取得更清晰源卷或独立权威版本，确认第 3 题是否遗漏一月至十月产量规律；确认前保留第 3(1) 的条件式 10% 与第 3(2) 的不可唯一确定结论。 |
| 1977 | `gk-1977-regular-fujian-science` | `planned` | 4 | 维持 blocked；取得更清晰源卷或权威答案，确认第 5 题一个角度、点位或图示是否存在排印错误；确认前不得补造 AP 距离。 |
| 1977 | `gk-1977-regular-inner-mongolia-arts` | `planned` | 2 | 维持 blocked；取得更清晰源卷或权威勘误，确认第 1(3) 根式的底数是否应为 1/16；确认后重做答案、盲核与 provenance，在确认前保留题面原式和源解答 -72 两种证据。 |
| 1977 | `gk-1977-regular-jiangsu` | `planned` | 2 | 维持 blocked；取得更清晰源卷或权威勘误，确认第 1(1) 负数半次幂是否为排印误写；确认前保留题面原式，并不得擅自改成可计算表达式。 |
| 1985 | `gk-1985-regular-guangdong-arts` | `planned` | 6 | 维持 blocked；取得同版权威说明或勘误明确“垂直”的计数口径；之前保留两种读法并标 U。 |
| 1985 | `gk-1985-regular-guangdong-science` | `planned` | 4 | 维持 blocked；取得同版可靠勘误或条件说明；之前保留 f(0) 未定并标 U。 |
| 1986 | `gk-1986-regular-guangdong-science` | `planned` | 21 | 维持 blocked；取得含有第 1(25) 题 A—E 图形的同版清晰源；确认前保留题干和答案表，禁止补画为源图。 |
| 1987 | `gk-1987-regular-guangdong-science` | `planned` | 6 | 维持 blocked；取得同版更清晰题面或权威勘误，确认第 1(17) 题 C 选项是否漏印“m⊥β”或其他条件；确认前保留固定源文字与答案表冲突，禁止擅改题面。 |
| 1988 | `gk-1988-regular-guangdong-science` | `planned` | 5 | 维持 blocked；取得包含第 23 小题右图的更完整固定源或独立可核验扫描页；在补齐前保留题面文字和固定源答案 A，不凭空补图。 |
| 1989 | `gk-1989-regular-guangdong-arts` | `planned` | 5 | 维持 blocked；取得可追溯的同版勘误、独立版本或可靠出版资料以核对 Q9；在证据到位前保留题面推导 B 与扫描答案 C，并保持 U/PENDING 和完成阻断。 |
| 1989 | `gk-1989-regular-guangdong-science` | `planned` | 3 | 维持 blocked；取得固定来源版本对应说明、同版更清晰题面或权威勘误以确认原句意图；在证据到位前保留原文和条件性答案，不解除阻断。 |
| 1990 | `gk-1990-regular-guangdong-science` | `planned` | 3 | 维持 blocked；取得可核验的同版完整题图或独立同版来源后复核题意与答案；不得凭模型记忆重建图形。 |
| 1990 | `gk-1990-regular-national-arts` | `planned` | 1 | 维持 blocked；取得能明确标示 V1/V2 与两侧对应关系的同版题页、权威答案或勘误；如始终无此证据，则继续保留无序比 7:5，并禁止给出唯一的 V1:V2。 |
| 1990 | `gk-1990-regular-national-science` | `planned` | 1 | 维持 blocked；取得同版权威答案、勘误或可核来源，确认V_1、V_2与两侧区域的对应关系后再登记有序比；未解决前保留无序比并维持阻塞。 |
| 1990 | `gk-1990-regular-shanghai` | `planned` | 2 | 维持 blocked；取得可回溯的同版书页或勘误，核定原变量及选项后更新转录/条件答案并复核。 |
| 1991 | `gk-1991-regular-shanghai` | `compiled` | 1 | 维持 blocked；取得同版原页或勘误确认上标应为 6（则答案 60）或确为 8（则应改为“无常数项”）；此前保留题面 8、卷内 60 与独立结论“无常数项”三说并列，整卷保持 blocked。 |
| 1994 | `gk-1994-shanghai` | `planned` | 18 | 维持 blocked；继续正式provenance、四版构建与视觉回执流程，不重复已完成的26题盲核。保留固定来源t≥2原文与[1/2,2)差异记录，不得把项目推导标成官方答案；来源身份与疑误未获可靠裁决前维持blocked。 |
| 1996 | `gk-1996-regular-national-arts` | `planned` | 3 | 维持 blocked；取得当年等比数列定义或可靠同版答案/勘误以裁定零首项是否纳入；此前保留两种条件分支。 |
| 1996 | `gk-1996-regular-national-science` | `planned` | 6 | 维持 blocked；取得同版原始题页或可靠勘误以裁定底数范围；此前保留两种合法底数分支。 |
| 1996 | `gk-1996-regular-shanghai-arts` | `compiled` | 6 | 维持 blocked；取得同版原始题页、可靠勘误或当年明确有向长度约定后裁定 Q15 A1；此前保留源题「直线 OA」、印载单解 (4,2) 与完整推导两解，整卷保持 blocked。 |
| 1996 | `gk-1996-regular-shanghai-science` | `planned` | 2 | 维持 blocked；取得同版原始题页、可靠勘误或当年明确有向长度约定后裁定Q15 A1；此前保留源题、印载单解与完整推导两解，整卷保持blocked，不据答案补条件。 |
| 1997 | `gk-1997-regular-national-arts` | `planned` | 6 | 维持 blocked；取得可追溯的同版完整题面或可信勘误；此前保留【原卷缺关系符号】占位及原题其他文字，不补猜关系。 |
| 1997 | `gk-1997-regular-national-science` | `complete` | 6 | 维持 blocked；取得独立同版题面或权威勘误；此前保留缺符号并维持阻断。 |
| 1998 | `gk-1998-regular-national-arts` | `planned` | 3 | 维持 blocked；取得可绑定到同一版次或官方勘误材料，核定原卷更正说明；核定前保留 U/PENDING，不把该卷标记为完成。 |
| 1999 | `gk-1999-regular-guangdong` | `planned` | 6 | 维持 blocked；取得可核验的同版完整题面、勘误或更清晰原页，确认该距离所指平面；此前题面保留字面，答案维持 U。 |
| 1999 | `gk-1999-regular-national-arts` | `complete` | 1 | 维持 blocked；独立复核本卷第 11 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 1999 | `gk-1999-regular-national-science` | `complete` | 1 | 维持 blocked；独立复核本卷第 11 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 1999 | `gk-1999-regular-shanghai-arts` | `planned` | 7 | 维持 blocked；取得同版可追溯原刊、勘误或可靠的题面/答案分开来源后复核；在此之前保留题面推导A与卷内C并列，不将任一方定为官方答案。 |
| 2000 | `gk-2000-regular-guangdong-unspecified` | `planned` | 5 | 维持 blocked；取得可追溯同版勘误或独立版本/可靠答案材料，确认题面或图示是否有缺漏；此前保留原文并将答案记为U/PENDING，不按选项猜填。 |
| 2000 | `gk-2000-regular-national-new-science` | `complete` | 1 | 维持 blocked；取得可追溯的同版勘误或可靠答案材料，确认题面是否漏字/图示是否另有解释；在此之前保留原题文字，将答案记为 U/PENDING，不选 A–D。 |
| 2000 | `gk-2000-regular-national-old-arts` | `complete` | 1 | 维持 blocked；取得可追溯的同版勘误或可靠答案材料，确认题面是否漏字/图示是否另有解释；在此之前保留原题文字，将答案记为 U/PENDING，不选 A–D。 |
| 2000 | `gk-2000-regular-national-old-science` | `complete` | 1 | 维持 blocked；取得可追溯的同版勘误或可靠答案材料，确认题面是否漏字/图示是否另有解释；在此之前保留原题文字，将答案记为 U/PENDING，不选 A–D。 |
| 2000 | `gk-2000-regular-shanghai-arts` | `planned` | 6 | 维持 blocked；取得可追溯且能与本卷版本绑定的原始出版页、正式答案或勘误；核实指数后再更新题面/答案与三角色 provenance。未取得前保持固定印式照录、U/PENDING 和 blocks_completion，不将同期副本当作官方裁定。 |
| 2000 | `gk-2000-regular-shanghai-science` | `planned` | 8 | 维持 blocked；取得可追溯的同版清晰副本、勘误或可靠同期材料，核定 Q12 原字及数列类型；此前按固定 PDF 保留“等此数列”，答案维持 U/PENDING，不按惯用表述替换。 |
| 2002 | `gk-2002-regular-beijing-science` | `planned` | 2 | 维持 blocked；取得可追溯的同版勘误或更强来源后，核定原题意并重算；在此之前保持题面原式、U/PENDING 与 blocker。 |
| 2002 | `gk-2002-regular-suyuyuegui` | `planned` | 5 | 维持 blocked；取得可绑定到同一版次或同一固定 PDF 的答案、勘误或可追溯定义材料，核定零公比约定；核定前保留 U/PENDING 与条件分支，不把该卷标记为完成。 |
| 2003 | `gk-2003-regular-beijing-arts` | `planned` | 4 | 维持 blocked；取得可追溯的同版勘误、答案材料或独立同版原件，确认 Q18 顶点记号的原卷意图；在此之前继续照录原文和图示，不静默统一字母。 |
| 2003 | `gk-2003-regular-beijing-science` | `planned` | 6 | 维持 blocked；取得可追溯的同版勘误、答案材料或独立同版原件以确认 Q17 边长原文；在此之前保留“底面边长的 3”的字面，不增补缺字。 |
| 2003 | `gk-2003-regular-national-old-arts` | `complete` | 1 | 维持 blocked；独立复核本卷第 11 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2003 | `gk-2003-regular-shanghai-arts` | `planned` | 5 | 维持 blocked；取得可追溯的同版答案、勘误或考试编写约定，确认“平面平行”是否包含重合或是否默认 α≠β；据新证据重新判断 Q14。在此之前保持 U/PENDING，不把预期选项 D 写成确定答案或官方答案。 |
| 2003 | `gk-2003-regular-shanghai-science` | `planned` | 5 | 维持 blocked；取得可追溯的同版答案、勘误或考试编写约定，确认“平面平行”是否包含重合或是否默认 α≠β；据新证据重新判断 Q14。在此之前保持 U/PENDING，不把预期选项 D 写成确定答案或官方答案。 |
| 2003 | `gk-2003-regular-yuegui` | `planned` | 1 | 维持 blocked；取得可绑定到同一版次或官方勘误材料，核定原卷选项勘误说明；核定前保留 U/PENDING，不把该卷标记为完成。 |
| 2003 | `gk-2003-spring-beijing-arts` | `planned` | 5 | 维持 blocked；取得可追溯的同版高清题页或可靠勘误，核定 Q11 图中字形；在此之前保留题干照录、图中文字形 uncertain 与完成阻断。 |
| 2004 | `gk-2004-regular-shanghai-arts` | `planned` | 2 | 维持 blocked；取得可追溯官方权威答案、评分标准或同期勘误以确认原题是否为除法或确系无解试题；在此之前将 Q17 保留 U/PENDING，不擅自修改题面符号。 |
| 2004 | `gk-2004-regular-shanghai-science` | `planned` | 2 | 维持 blocked；取得可追溯官方试题、同版答案或勘误确认原题第 (2) 问集合符号；在此之前将 Q19(2) 保留 U/PENDING，条件性解集不写为确定结论。 |
| 2004 | `gk-2004-spring-anhui-arts` | `planned` | 5 | 维持 blocked；取得可追溯的同版勘误或独立同期题面/答案材料，核实是否漏印了对 b_n 的符号或取值范围限制；核实前保留原题与非唯一推导，将整卷 production_state 保持 blocked。 |
| 2004 | `gk-2004-spring-beijing-arts` | `planned` | 1 | 维持 blocked；取得可追溯的同版高清题页、原始扫描或可靠勘误，核定 Q20 尾问是否脱“式”及其完整原文；核实前继续照录“计算公以及”，保留转录标记并保持整卷完成阻断。 |
| 2004 | `gk-2004-spring-shanghai` | `planned` | 7 | 维持 blocked；取得可追溯同版原卷或明确勘误，核实包含条件；在此之前保留条件性答案和待核状态。 |
| 2005 | `gk-2005-regular-national-1-science` | `planned` | 1 | 维持 blocked；取得清晰勘误或同版源确认第 4 题选项 C；在此之前保留固定源字面与独立计算结论。 |
| 2005 | `gk-2005-regular-shanghai-arts` | `planned` | 3 | 维持 blocked；取得可追溯同版答案、解析或勘误以确认“最小”是否允许并列；在此之前保留U/PENDING，不替来源补充唯一性条件。 |
| 2005 | `gk-2005-regular-shanghai-science` | `planned` | 4 | 维持 blocked；取得可追溯同版答案、解析或勘误以确认“最小的是一个四棱柱”是否要求唯一最小；在此之前保留 U/PENDING，不替来源补充唯一性条件。 |
| 2006 | `gk-2006-regular-anhui-arts` | `planned` | 3 | 维持 blocked；取得可追溯的同版题页或可靠勘误核对 Q2 题干和选项，在此之前保留无匹配选项及阻断状态。 |
| 2006 | `gk-2006-regular-anhui-science` | `planned` | 1 | 维持 blocked；取得可追溯的同版完整题面或可靠勘误，核明椭圆方程右侧后重新独立求解并更新答案及逐题来源记录。 |
| 2006 | `gk-2006-regular-chongqing-science` | `planned` | 4 | 维持 blocked；取得可追溯的同版勘误或独立题面版本，确认 Q20(1) 条件中的字母；在证据出现前保留原印 a 与 U/PENDING，不推测改为 c，也不据此补解。 |
| 2006 | `gk-2006-regular-guangdong` | `planned` | 9 | 维持 blocked；取得可追溯的同版完整题面、正式勘误或其他可裁决材料；核明对象后再独立求解并更新题面、答案和逐题 provenance。 |
| 2006 | `gk-2006-regular-hubei-arts` | `planned` | 5 | 维持 blocked；取得可追溯的明确独立性条件、正式答案/勘误或其他可裁定材料；此前保持Q12为U/PENDING，不把二项独立假设当作原题条件。 |
| 2006 | `gk-2006-regular-hubei-science` | `planned` | 2 | 维持 blocked；取得可追溯的同版可靠复本、正式勘误或其他可裁决材料；此前保留固定题面原文及 U/PENDING，不猜题面或答案。 |
| 2006 | `gk-2006-regular-hunan-arts` | `planned` | 1 | 维持 blocked；取得可追溯的明确跨矿复查独立性条件、正式答案/勘误或其他可裁定同版材料；此前保持第17题（3）为 U/PENDING，不把 0.41 写成无条件答案。 |
| 2006 | `gk-2006-regular-hunan-science` | `planned` | 1 | 维持 blocked；取得同版权威答案、勘误或明确适用于整改复查阶段的跨矿联合独立性材料后裁定；此前保留 Q17（3）为 U/PENDING，不把 0.41 写成无条件答案。 |
| 2006 | `gk-2006-regular-jiangxi-arts` | `planned` | 4 | 维持 blocked；取得可追溯的同版可靠复本、正式勘误或可裁决答案材料；在此之前不推定应改题干、选项或逻辑方向。 |
| 2006 | `gk-2006-regular-liaoning-arts` | `planned` | 1 | 维持 blocked；取得可追溯的同版完整复本、正式勘误或其他能说明 P 定义的可靠材料后再裁定；此前保留 APCD 原字样和 U/PENDING，不推测改为 ABCD，也不据此求 a,d。 |
| 2006 | `gk-2006-regular-national-1-arts` | `complete` | 1 | 维持 blocked；独立复核本卷第 8 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2006 | `gk-2006-regular-shaanxi-arts` | `planned` | 4 | 维持 blocked；取得可追溯的同版题面、勘误或能确认遗漏条件的独立材料；此前保留 U/PENDING，不从选项反推条件或选择唯一答案。 |
| 2006 | `gk-2006-regular-shaanxi-science` | `planned` | 4 | 维持 blocked；取得可追溯的独立题面或明确勘误，消除“甲和乙不同去”的语义歧义；此前保留原字，不推断选派关系或给唯一方案数。 |
| 2006 | `gk-2006-regular-shandong-science` | `planned` | 4 | 维持 blocked；取得可追溯的同版可靠复本、正式勘误或其他可裁决材料；此前保留固定题面原文及 U/PENDING，不猜题面或答案。 |
| 2006 | `gk-2006-regular-tianjin-arts` | `planned` | 1 | 维持 blocked；查找并核对同版可靠复本、正式勘误或可追溯的答案材料；未取得可核来源前，Q14答案继续记 U，不补造第二个方程，保留题面原文。 |
| 2006 | `gk-2006-regular-tianjin-science` | `planned` | 6 | 维持 blocked；查找并核对同版可靠复本、正式勘误或可追溯答案材料；未取得可核来源前，题面保持原样，Q2答案记 U，不选择不匹配选项。 |
| 2007 | `gk-2007-regular-beijing-arts` | `planned` | 5 | 维持 blocked；取得可追溯的同版材料，明确六位乘客下车选择之间的联合独立性，或取得可裁定的正式答案/勘误；此前保持 Q18 两问为 U/PENDING，不将独立模型条件值写作无条件答案。 |
| 2007 | `gk-2007-regular-beijing-science` | `transcription_draft` | 1 | 维持 blocked；找到可逐页比对的独立同期题面或清晰版本核实 Q19 术语；核实前保留“半轴长”原文，不静默改成“长半轴长”，并将依赖图示尺寸得到的公式明确标作编者推导。 |
| 2007 | `gk-2007-regular-shandong-science` | `complete` | 1 | 维持 blocked；取得可核查的官方原卷或同版勘误，核实①的负号与②的函数定义域后重新定案；未定案前原样保留试题，答案待核，不进入题库正文。 |
| 2007 | `gk-2007-regular-shanghai-arts` | `planned` | 1 | 维持 blocked；取得可追溯的同版答案、解析或勘误以明确 Q21(3) 是否承接（1）的等边焦点条件；在此之前保留两种条件结果和 U/PENDING，不把特例写成一般答案。 |
| 2007 | `gk-2007-regular-sichuan-arts` | `planned` | 4 | 维持 blocked；取得同版官方答案或勘误确认第 12 题正确选项的字面（应为 2√21/3）；在此之前保留原页四个选项与独立推导结论，不擅自改选项，也不把该题标作已解决。 |
| 2007 | `gk-2007-regular-sichuan-science` | `planned` | 3 | 维持 blocked；取得同版答案、解析或勘误确认 (D) 是否应为 2√21/3；在此之前保留原页四个选项与独立推导结论，不擅自把 (D) 改成正解，也不把该题标作已完成。 |
| 2007 | `gk-2007-zhejiang-arts` | `complete` | 1 | 维持 blocked；原页第 9 题 (A)、(B) 两选项逐字均印作 \|2b\|<\|a−2b\|（pdftotext 文字层与 400 dpi 放大两次核对，非渲染伪影）。在本题约定下该式恒成立、(C)(D) 所述 \|2a\|≷\|2a−b\| 不由题设确定，导致 (A)(B) 同真、无唯一正确项。按 U 保留、不擅改选项；取得同版题面或勘误确定 (A)(B) 哪项本意为真（另一项应为假命题）后改正并复核答案，再解除阻断。 |
| 2008 | `gk-2008-anhui-arts` | `complete` | 1 | 维持 blocked；原页第 6 题 (C)、(D) 两选项逐字均印作 f⁻¹(x)=1−√(x−1)（x≥2）（pdftotext 文字层与 300 dpi 放大核对，非渲染伪影）。独立推导即此式，故 (C)(D) 同真、本题无唯一正确项。按 U 保留、不擅改选项；取得同版题面或勘误确定 (C)(D) 哪项本意为真后改正并复核，再解除阻断。 |
| 2008 | `gk-2008-beijing-arts` | `planned` | 2 | 维持 blocked；取得同版官方勘误或更清晰原页，确认第 14 题是否应删除混入的植树题文字；确认后按官方字面重录该题并重跑 provenance 与逐页复核。在此之前照录固定源，只回答可判定的条件序号。 |
| 2008 | `gk-2008-regular-national-1-arts` | `complete` | 2 | 维持 blocked；独立复核本卷第 11、12 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2008 | `gk-2008-regular-national-2-arts` | `planned` | 1 | 维持 blocked；取得同版官方答案或清晰勘误，确认是否隐含排除公差为零；在此之前保留两个合法值，并在解析中说明分支。 |
| 2008 | `gk-2008-regular-national-2-science` | `complete` | 10 | 维持 blocked；独立复核本卷第 2、4、6、7、9、10、11、16、21、22 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2008 | `gk-2008-spring-shanghai` | `planned` | 2 | 维持 blocked；取得可追溯同版原件或可靠正式勘误，核定‘凹多面体’题面与印载答案符号的冲突；此前保留答案 U 与两种证据并列，不改题面、不将副本答案称官方答案，并保持整卷完成阻断。 |
| 2009 | `gk-2009-beijing-arts` | `planned` | 1 | 维持 blocked；取得同版官方勘误或更清晰原页，确认第 14 题定义是否应有「且 k+1∉A」；确认后按官方字面重录并重跑该题 provenance 与逐页复核。在此之前照录原页，答案同时给出字面 0 与官方同题 6。 |
| 2009 | `gk-2009-jiangsu` | `planned` | 3 | 维持 blocked；取得同版完整原页或官方勘误，确认第 19 题是否印有 3≤m_A≤12、5≤m_B≤20 的单价范围；确认后按补全的题面重解 (2)(3)，把该题答案由 U 改为实际取值，并重跑本题 provenance 与逐页复核。 |
| 2009 | `gk-2009-liaoning-arts` | `planned` | 2 | 维持 blocked；取得同版官方勘误或更清晰原页，确认第 17 题第 (2) 问首字是「求」还是「若」；确认后按官方字面改写该句并重跑本题 provenance 与逐页复核。 |
| 2009 | `gk-2009-nceq-science` | `complete` | 6 | 维持 blocked；取得同版官方勘误或官方答案，确认第 21 题第 (2) 问结论应为 β−α>6；确认后改正题面符号并重跑本题 provenance 与逐页复核。 |
| 2009 | `gk-2009-regular-national-1-arts` | `planned` | 1 | 维持 blocked；取得同版官方勘误或其他可靠版本，确认第 12、13 题是否确为重复题；在此之前保留固定源字面与两个相同的独立计算结果。 |
| 2009 | `gk-2009-regular-national-2-science` | `complete` | 6 | 维持 blocked；独立复核本卷第 3、7、11、15、20、22 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2009 | `gk-2009-shandong-arts` | `planned` | 2 | 维持 blocked；取得同版官方勘误或更清晰原页，确认第 17 题极值点是否应为 5π/6（或其它值）；确认后按官方字面重录该句并重跑本题 provenance 与逐页复核。 |
| 2009 | `gk-2009-shandong-science` | `complete` | 1 | 维持 blocked；取得同版官方勘误或更清晰原页，确认第 17 题第 (2) 问的自变量是 C/3 还是 C/2、以及「C 为锐角」是否为衍文；确认后按官方字面改编并重跑本题 provenance 与逐页复核。 |
| 2009 | `gk-2009-shanghai-arts` | `planned` | 1 | 维持 blocked；取得同版官方勘误或更清晰原页，确认丙的区间下限是否为 127；确认后按官方字面重录并重跑该题 provenance 与逐页复核。在此之前照录原页，答案记为乙并注明重叠。 |
| 2009 | `gk-2009-shanghai-science` | `planned` | 1 | 维持 blocked；取得同版官方勘误或更清晰原页，确认丙的区间下限是否为 127；确认后按官方字面重录并重跑该题 provenance 与逐页复核。在此之前照录原页，答案记为乙并注明重叠。 |
| 2009 | `gk-2009-sichuan-science` | `planned` | 2 | 维持 blocked；取得同版官方勘误或更清晰原页，确认第 11 题 (B) 是否为 288；确认后按官方字面重录该选项并重跑本题 provenance 与逐页复核。在此之前照录原页四个选项，第 11 题记 U。 |
| 2009 | `gk-2009-spring-shanghai` | `planned` | 2 | 维持 blocked；取得可追溯的同版清晰题页或可靠正式勘误以核定 ∠A₁AC 条件，再重新求解并盲核；此前保留题面缺项、答案 U，并保持整卷完成阻断。 |
| 2012 | `gk-2012-regular-national-outline-science` | `complete` | 2 | 维持 blocked；独立复核本卷第 8 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2013 | `gk-2013-regular-national-1-arts` | `planned` | 4 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2013 | `gk-2013-regular-national-1-science` | `planned` | 4 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2013 | `gk-2013-regular-national-2-arts` | `planned` | 3 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2013 | `gk-2013-regular-national-2-science` | `planned` | 3 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2014 | `gk-2014-regular-fujian-arts` | `complete` | 1 | 维持 blocked；独立复核本卷第 6 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。 |
| 2014 | `gk-2014-regular-national-1-arts` | `planned` | 3 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2014 | `gk-2014-regular-national-1-science` | `planned` | 3 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2014 | `gk-2014-regular-national-2-arts` | `planned` | 3 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2014 | `gk-2014-regular-national-2-science` | `planned` | 7 | 维持 blocked；取得可审计的原卷作答规则页，明确第22–24题作答属性后复核并结案；当前保留题面全部24题，不猜必答或选答。 |
| 2015 | `gk-2015-regular-hunan-science` | `planned` | 1 | 维持 blocked；取得适用于本卷的可追溯定义原页或授权答案后裁定定义约定，并独立复核Q14答案与解析。 |
| 2015 | `gk-2015-regular-national-1-arts` | `planned` | 1 | 维持 blocked；取得明确勘误或官方说明；此前保留原题记号并将该小问标 U。 |
| 2015 | `gk-2015-regular-national-1-science` | `planned` | 1 | 维持 blocked；取得明确勘误或官方说明；此前保留原题记号并将该小问标 U。 |
| 2015 | `gk-2015-regular-shaanxi-science` | `planned` | 3 | 维持 blocked；寻找可追溯来源确认概率模型，或保留按均匀模型的条件结论。 |
| 2016 | `gk-2016-regular-beijing-arts` | `complete` | 5 | 维持 blocked；核验官方原卷或勘误中跳绳决赛名额；在此之前第8题答案按needs-review处理。 |
| 2016 | `gk-2016-regular-national-1-arts` | `planned` | 4 | 维持 blocked；查找该题官方答案或命题说明，确认“公共点都在”是否预设非空交集；消歧前保留惯常解读 a=1 但标 U，并阻止该卷完成。 |
| 2016 | `gk-2016-regular-national-1-science` | `planned` | 2 | 维持 blocked；查找该题官方答案或命题说明，确认“公共点都在”是否预设非空交集；消歧前保留惯常解读 a=1 但标 U，并阻止该卷完成。 |
| 2016 | `gk-2016-regular-national-2-science` | `planned` | 4 | 维持 blocked；核对原卷组题说明或考试机构勘误，明确“高出60%”表示恰好还是至少；未消歧前保留 U 并阻止该卷完成。 |
| 2016 | `gk-2016-regular-national-3-arts` | `planned` | 1 | 维持 blocked；原题允许 M=F、E=O，离心率任意；补充 E≠O 时才得到 e=1/3（选 A）。保留原题和 U；须取得来源勘误或明确的非退化约定后才可消除唯一性问题。 |
| 2016 | `gk-2016-regular-national-3-science` | `planned` | 1 | 维持 blocked；原题允许 M=F、E=O，离心率任意；补充 E≠O 时才得到 e=1/3（选 A）。保留原题和 U；须取得来源勘误或明确的非退化约定后才可消除唯一性问题。 |
| 2017 | `gk-2017-regular-national-2-arts` | `planned` | 7 | 维持 blocked；取得可追溯的同版官方勘误或可靠说明，确认原卷是否遗漏用于选定公比的条件；若无勘误，继续保留所有满足原题的分支并标为 U。 |
| 2017 | `gk-2017-regular-national-3-science` | `planned` | 3 | 维持 blocked；取得同版可靠勘误或来源说明以确认原题遗漏的选解条件；若无勘误，保留两组满足原题的解并标 U，不补造条件。 |
| 2017 | `gk-2017-regular-tianjin-science` | `planned` | 7 | 维持 blocked；取得同版官方勘误或可靠来源说明确认是否漏印条件；在此之前保留两值并标 U。 |
| 2017 | `gk-2017-spring-shanghai` | `planned` | 6 | 维持 blocked；查找官方勘误或独立同版原卷/答案以裁定差异；保持编者答案为非官方，不以模型推测改写。 |
| 2018 | `gk-2018-regular-beijing-arts` | `planned` | 2 | 维持 blocked；取得可追溯的原卷或明确勘误，核对第9题向量条件后复核答案；核实前保留原貌和条件性结论。 |
| 2018 | `gk-2018-regular-beijing-science` | `planned` | 2 | 维持 blocked；取得可追溯的原卷或明确勘误，核对第16题几何体名称和结构后复核各问；核实前保留原文及条件性推导。 |
| 2018 | `gk-2018-regular-national-3-science` | `complete` | 2 | 维持 blocked；取得可追溯原卷或勘误核对第19题矩形边长条件，再复核第（2）问；核实前保留依边长的表达式及待核状态。 |
| 2018 | `gk-2018-spring-shanghai` | `planned` | 3 | 维持 blocked；寻找可追溯的独立同版题面或勘误，确认 y=cos x 是否对应未印出的 f(x) 定义；核实前保留原文及条件推导，答案保持U/PENDING。 |
| 2019 | `gk-2019-spring-shanghai` | `planned` | 6 | 维持 blocked；取得可追溯的同版题面或可靠勘误，确认五天是否必须每日有人参加；未确认前保留24与500两种条件分支及待核状态。 |
| 2020 | `gk-2020-spring-shanghai` | `planned` | 3 | 维持 blocked；取得可追溯的同版题面/勘误或明确采用的命题约定；确认前保留答案 U 与线段解释下的条件结论，不把该范围补写进原题。 |
| 2021 | `gk-2021-regular-national-a-science` | `planned` | 7 | 维持 blocked；取得同版官方勘误或其他权威同版文本，确认 B、D 重复是否为源卷印刷错误；在此之前保留选项原文与独立答案 A，不自行订正源卷。 |
| 2021 | `gk-2021-regular-national-b-arts` | `planned` | 2 | 维持 blocked；取得该版官方答案、勘误或其他权威同版文本，确认第 23(2) 题是否省略了“对任意 x 恒成立”等量词；在证据到位前保留题面原文，将 a>−3/2 明确标作全称解释下的条件答案，不宣称唯一结论。 |
| 2021 | `gk-2021-regular-national-b-science` | `planned` | 6 | 维持 blocked；取得该版官方答案、勘误或其他权威同版文本，确认第 23(2) 题省略量词是否为源卷原貌；在证据到位前保留题面原文，并将 a>−3/2 仅标作全称解释下的条件答案，同时注明存在解释对应全体实数。 |
| 2021 | `gk-2021-spring-shanghai` | `planned` | 4 | 维持 blocked；核对本卷采用的等比数列定义或可追溯命题约定；取得证据前保留两种范围与U/PENDING。 |
| 2022 | `gk-2022-regular-national-b-science` | `planned` | 6 | 维持 blocked；核实源题对 N 分支及 M、N 顺序的定义；补足条件后再确定选项。 |
| 2025 | `gk-2025-beijing` | `complete` | 3 | 维持 blocked；独立复核本卷第 14、15 题的修订与固定原页，登记可复算证据后按新输入重建并重审四版；不可沿用旧签名。第 14 题须另对照原图核对实际渲染的拓扑和实虚线。 |
| 2025 | `gk-2025-regular-national-1` | `legacy_unverified` | 7 | 维持 blocked；对官方原卷该处做正面定向核查后二选一：若官方为 sin²C，则补一条与 2024 新高考Ⅱ Q19 同规格的勘误裁决（来源页 + 旧/新题面 SHA-256 + 删改理由），本题转 passed；若官方与上游源印同为 sin C，则规范源 2025/2025_数学真题_试题.md 第 74 行须改回源印字面。在官方层面核实之前，两个方向都不得径自执行 |
| 2026 | `gk-2026-regular-beijing-recall` | `planned` | 9 | 维持 blocked；取得可追溯至考试机构的完整同版正式卷或勘误，逐项裁定 Q10 选项；之前保留固定来源字面、条件性区间和 U/PENDING，不选定版本。 |
| 2026 | `gk-2026-regular-national-1-recall` | `legacy_unverified` | 13 | 维持 blocked；需从上游之外获得教育部考试院发布的 2026 全国 1 卷官方正式卷，方可解除本身份问题；上游件页眉自陈回忆版（对照件 sha256 f6f8ed7cdab86bedd7b3d261b7066c97a9fe24e3ad71538d1d01e6ce03f3fcb1），绑定通道关闭——在取得官方正式卷之前，不得将本卷与任何上游 source 绑定，也不得据「与回忆版逐题一致」推断与正式卷一致 |
