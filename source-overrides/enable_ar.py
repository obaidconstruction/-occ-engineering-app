from pathlib import Path
import sys

root = Path(sys.argv[1])
p = root / "lib" / "main.dart"
s = p.read_text(encoding="utf-8")

s = s.replace(
    "import 'package:flutter/material.dart';",
    "import 'package:flutter/material.dart';\nimport 'package:ar_flutter_plugin_plus/ar_flutter_plugin_plus.dart';\nimport 'package:ar_flutter_plugin_plus/managers/ar_anchor_manager.dart';\nimport 'package:ar_flutter_plugin_plus/managers/ar_location_manager.dart';\nimport 'package:ar_flutter_plugin_plus/managers/ar_object_manager.dart';\nimport 'package:ar_flutter_plugin_plus/managers/ar_session_manager.dart';\nimport 'package:ar_flutter_plugin_plus/models/ar_anchor.dart';\nimport 'package:ar_flutter_plugin_plus/models/ar_hittest_result.dart';\nimport 'package:ar_flutter_plugin_plus/datatypes/config_planedetection.dart';\nimport 'package:vector_math/vector_math_64.dart' show Vector3;",
    1,
)
s = s.replace("CameraMeasurePage(pashto: pashto)", "ARMeasurePage(pashto: pashto)")
s = s.replace(
    "t('د اندازې وسیله', 'Measurement Guide'), t('د اندازې لارښود او ثبت', 'Measurement guide and notes')",
    "t('AR اندازه‌ګیري', 'AR Measurement'), t('د کامرې له لارې د دوو نقطو واټن', 'Measure between two points with the camera')",
)
s = s.replace(
    "(Icons.camera_alt, t('د کامرې اندازه‌ګیري', 'Camera Measurement'), 4)",
    "(Icons.view_in_ar, t('AR اندازه‌ګیري', 'AR Measurement'), 4)",
)
s = s.replace(
    "_note(t('د کامرې ژوندۍ AR اندازه‌ګیري په دې نسخه کې لا فعاله نه ده؛ دا برخه اوس لارښود ښيي.', 'Live AR camera measurement is not enabled in this version; this section currently provides guidance.'))",
    "_note(t('د AR اندازه‌ګیري لپاره د ARCore ملاتړ لرونکی موبایل او Google Play Services for AR ته اړتیا ده.', 'AR measurement requires an ARCore-supported phone and Google Play Services for AR.'))",
)
old_3d = "child:CustomPaint(painter:BuildingPainter(floors),child:const SizedBox.expand()))"
new_3d = "child:InteractiveViewer(minScale:0.7,maxScale:3.5,panEnabled:true,scaleEnabled:true,child:CustomPaint(painter:BuildingPainter(floors),child:const SizedBox.expand())))"
if old_3d not in s:
    raise SystemExit("Could not find the 3D preview surface")
s = s.replace(old_3d, new_3d, 1)

start = s.index("class CameraMeasurePage extends StatelessWidget")
end = s.index("\n\nclass _ToolsTab", start)
ar_code = r'''class ARMeasurePage extends StatefulWidget {
  final bool pashto;
  const ARMeasurePage({super.key, required this.pashto});
  @override
  State<ARMeasurePage> createState() => _ARMeasurePageState();
}

class _ARMeasurePageState extends State<ARMeasurePage> {
  ARSessionManager? sessionManager;
  ARAnchorManager? anchorManager;
  final List<ARAnchor> anchors = [];
  final List<Vector3> points = [];
  double? measuredDistance;
  bool busy = false;
  String t(String p, String e) => widget.pashto ? p : e;

  void onARViewCreated(ARSessionManager session, ARObjectManager objects,
      ARAnchorManager anchor, ARLocationManager location) {
    sessionManager = session;
    anchorManager = anchor;
    session.onInitialize(showFeaturePoints: false, showPlanes: true,
        showWorldOrigin: false, handleTaps: true);
    session.onPlaneOrPointTap = onPlaneTap;
  }

  Future<void> onPlaneTap(List<ARHitTestResult> hits) async {
    if (busy || points.length >= 2 || anchorManager == null) return;
    final planeHits = hits.where((hit) => hit.type == ARHitTestResultType.plane);
    if (planeHits.isEmpty) return;
    final hit = planeHits.first;
    setState(() => busy = true);
    try {
      final anchor = ARPlaneAnchor(transformation: hit.worldTransform);
      final added = await anchorManager!.addAnchor(anchor);
      if (added == true && mounted) {
        final point = hit.worldTransform.getTranslation();
        setState(() {
          anchors.add(anchor);
          points.add(point);
          if (points.length == 2) measuredDistance = points[0].distanceTo(points[1]);
        });
      }
    } catch (_) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text(t('د AR نقطه ثبت نه شوه. بیا هڅه وکړئ.', 'Could not place the AR point. Try again.'))));
    } finally {
      if (mounted) setState(() => busy = false);
    }
  }

  Future<void> resetPoints() async {
    for (final anchor in anchors) {
      try { await anchorManager?.removeAnchor(anchor); } catch (_) {}
    }
    if (mounted) setState(() { anchors.clear(); points.clear(); measuredDistance = null; });
  }

  @override
  void dispose() {
    sessionManager?.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: Text(t('AR اندازه‌ګیري', 'AR Measurement'))),
    body: Stack(children: [
      ARView(
        planeDetectionConfig: PlaneDetectionConfig.horizontalAndVertical,
        permissionPromptDescription: t('د AR لپاره کامرې ته اجازه ورکړئ.', 'Allow camera access to use AR.'),
        permissionPromptButtonText: t('اجازه ورکړئ', 'Grant permission'),
        onARViewCreated: onARViewCreated,
      ),
      Positioned(top: 12, left: 12, right: 12, child: Card(
        color: Colors.black.withOpacity(.72),
        child: Padding(padding: const EdgeInsets.all(12), child: Text(
          t('موبایل ورو ورو وخوځوئ تر څو سطحه وپېژندل شي، بیا د لومړۍ او دوهمې نقطې لپاره پر سطحه ټچ وکړئ.',
            'Move the phone slowly to detect a surface, then tap the surface once for point 1 and again for point 2.'),
          style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600),
        )),
      )),
      Positioned(bottom: 16, left: 12, right: 12, child: Card(
        color: Colors.black.withOpacity(.78),
        child: Padding(padding: const EdgeInsets.all(14), child: Column(mainAxisSize: MainAxisSize.min, children: [
          Text(t('ټاکل شوې نقطې', 'Points placed') + ': ' + points.length.toString() + '/2',
            style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
          const SizedBox(height: 6),
          Text(measuredDistance == null
            ? t('د واټن د معلومولو لپاره دوه نقطې وټاکئ.', 'Select two points to calculate the distance.')
            : t('واټن', 'Distance') + ': ' + measuredDistance!.toStringAsFixed(3) + ' m  (' + (measuredDistance! * 100).toStringAsFixed(1) + ' cm)',
            style: const TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.w900),
            textAlign: TextAlign.center),
          const SizedBox(height: 8),
          OutlinedButton.icon(onPressed: points.isEmpty || busy ? null : resetPoints,
            icon: const Icon(Icons.refresh), label: Text(t('له سره پیل', 'Reset points'))),
          if (busy) const Padding(padding: EdgeInsets.all(6),
            child: SizedBox(width: 20, height: 20, child: CircularProgressIndicator(strokeWidth: 2))),
          Text(t('یادونه: دا د AR اټکلي اندازه ده؛ د ساختماني کار لپاره یې په متر تایید کړئ.',
            'Note: AR gives an estimate; verify dimensions with a tape measure before construction.'),
            style: const TextStyle(color: Colors.white70, fontSize: 11), textAlign: TextAlign.center),
        ])),
      )),
    ]),
  );
}'''
s = s[:start] + ar_code + s[end:]

if "ARView(" not in s or "ARMeasurePage" not in s or "CameraMeasurePage" in s:
    raise SystemExit("AR measurement source patch did not apply")
p.write_text(s, encoding="utf-8")
print("AR two-point measuring and interactive 3D pan/zoom enabled.")
