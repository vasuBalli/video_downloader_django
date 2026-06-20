import yt_dlp

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class VideoInfoAPIView(APIView):

    def post(self, request):
        url = request.data.get("url")

        if not url:
            return Response(
                {"success": False, "message": "URL is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            ydl_opts = {
                "quiet": True,
                "skip_download": True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

            formats = []

            for f in info.get("formats", []):
                if f.get("url"):
                    formats.append({
                        "format_id": f.get("format_id"),
                        "ext": f.get("ext"),
                        "quality": f.get("format_note"),
                        "height": f.get("height"),
                    })

            return Response({
                "success": True,
                "title": info.get("title"),
                "thumbnail": info.get("thumbnail"),
                "duration": info.get("duration"),
                "uploader": info.get("uploader"),
                "formats": formats
            })

        except Exception as e:
            return Response(
                {"success": False, "message": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class DownloadAPIView(APIView):

    def post(self, request):
        url = request.data.get("url")

        if not url:
            return Response(
                {"success": False, "message": "URL is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            ydl_opts = {
                "quiet": True,
                "skip_download": True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)

            best_format = None

            for fmt in reversed(info.get("formats", [])):
                if fmt.get("url"):
                    best_format = fmt
                    break

            return Response({
                "success": True,
                "title": info.get("title"),
                "thumbnail": info.get("thumbnail"),
                "download_url": best_format.get("url") if best_format else None
            })

        except Exception as e:
            return Response(
                {"success": False, "message": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
